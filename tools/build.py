"""Construye js/songs.js para HitsMovidón.

Fuentes:
  - tools/songs_src.py            canciones elegidas a mano (año comprobado)
  - tools/apple_*.tsv             listas de Apple Music exportadas con osascript (título, artista, año, disco)
  - tools/spotify_*.html          páginas "embed" de listas de Spotify (open.spotify.com/embed/playlist/ID)

Para cada canción busca:
  - Spotify (solo las de listas de Spotify): fecha de salida y previsualización de 30 s
  - iTunes: previsualización de 30 s y la fecha más antigua del mismo artista y título
  - YouTube: hasta 3 vídeos que se pueden poner dentro de una web

Todo se guarda en tools/cache/ para no repetir búsquedas. Uso:
  SSL_CERT_FILE=$(python3 -m certifi) python3 tools/build.py
"""
import glob, html, json, os, re, sys, time, unicodedata, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from difflib import SequenceMatcher

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CACHE = os.path.join(HERE, "cache")
os.makedirs(CACHE, exist_ok=True)
sys.path.insert(0, HERE)
from songs_src import songs as base_songs, indie_artists

UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 Safari/605.1.15",
      "Accept-Language": "es-ES,es;q=0.9"}

# Canciones de las listas que no entran: versiones en directo y similares (título normalizado).
SKIP = {"el equilibrio es imposible"}
# Año corregido a mano cuando las fuentes dan el de una reedición: (artista normalizado, título normalizado) -> año
YEAR_FIX = {("leiva", "gigante"): 2024}
# Artista corregido cuando el año es el de la versión original: (artista normalizado, título normalizado) -> artista
ARTIST_FIX = {("melon diesel", "contracorriente"): "Melon Diesel"}


def get(url, timeout=20):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "ignore")


def norm(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    s = s.replace("&", " y ")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", s)).strip()


def clean_title(t):
    t = re.sub(r"\s*[\(\[](feat|ft|con|with)\.?\s[^\)\]]*[\)\]]", "", t, flags=re.I)
    t = re.sub(r"\s*[\(\[](single|versi[oó]n comentada|remaster[^\)\]]*|radio edit)[\)\]]", "", t, flags=re.I)
    t = re.sub(r"\s+-\s+(original song from.*|.*directo.*|remaster.*)$", "", t, flags=re.I)
    t = re.sub(r"^NEXO\s*\d+\.\s*", "", t)
    t = t.replace("P**o", "Puto")  # Apple Music censura el título de Dani Martín
    return t.strip()


def main_artists(a):
    """'Arde Bogotá & Dani Fernández' -> ['arde bogota', 'dani fernandez']"""
    parts = re.split(r"\s*(?:&|,|\bfeat\.?|\bft\.?|\bcon\b|\bx\b)\s*", a, flags=re.I)
    return [norm(p) for p in parts if norm(p)]


def key(s):
    return norm(clean_title(s["title"])) + "|" + main_artists(s["artist"])[0]


def cached(name, fn):
    path = os.path.join(CACHE, name)
    if os.path.exists(path):
        return json.load(open(path))
    v = fn()
    json.dump(v, open(path, "w"), ensure_ascii=False)
    return v


# ---------------- listas ----------------
def apple_lists():
    out = []
    for f in sorted(glob.glob(os.path.join(HERE, "apple_*.tsv"))):
        name = "apple:" + os.path.basename(f)[6:-4]
        for line in open(f, encoding="utf-8"):
            p = line.rstrip("\n").split("\t")
            if len(p) < 3 or not p[0]:
                continue
            out.append({"title": clean_title(p[0]), "artist": p[1], "year": int(p[2] or 0) or None,
                        "src": [name], "raw_title": p[0]})
    return out


def spotify_lists():
    out = []
    for f in sorted(glob.glob(os.path.join(HERE, "spotify_*.html"))):
        name = "spotify:" + os.path.basename(f)[8:-5]
        h = open(f, encoding="utf-8").read()
        m = re.search(r'<script id="__NEXT_DATA__" type="application/json">(.*?)</script>', h, re.S)
        e = json.loads(m.group(1))["props"]["pageProps"]["state"]["data"]["entity"]
        for t in e.get("trackList", []):
            out.append({"title": clean_title(html.unescape(t["title"])), "raw_title": t["title"],
                        "artist": " & ".join(a.strip() for a in t["subtitle"].split(",")),
                        "year": None, "src": [name], "spid": t["uri"].split(":")[-1]})
    # listas privadas leídas desde la web de Spotify con tu sesión: tools/spotify_*.json
    for f in sorted(glob.glob(os.path.join(HERE, "spotify_*.json"))):
        name = "spotify:" + os.path.basename(f)[8:-5]
        for t in json.load(open(f, encoding="utf-8"))["tracks"]:
            out.append({"title": clean_title(t["title"]), "raw_title": t["title"], "artist": " & ".join(t["artists"]),
                        "year": None, "src": [name], "spid": t["id"]})
    return out


def spotify_track(spid):
    def fetch():
        try:
            h = get("https://open.spotify.com/embed/track/" + spid)
            m = re.search(r'<script id="__NEXT_DATA__" type="application/json">(.*?)</script>', h, re.S)
            e = json.loads(m.group(1))["props"]["pageProps"]["state"]["data"]["entity"]
            return {"date": (e.get("releaseDate") or {}).get("isoString", "")[:10],
                    "sp": (e.get("audioPreview") or {}).get("url")}
        except Exception as ex:
            print("  ! spotify", spid, ex, file=sys.stderr)
            return None
    return cached(f"sp_{spid}.json", fetch)


# ---------------- iTunes ----------------
LAST = [0.0]
BAD = ["karaoke", "instrumental", "remix", "cover", "tribute", "tributo", "originally performed", "made famous",
       "in the style", "8 bit", "piano version", "lullaby", "sped up", "slowed", "en directo", "directo", "live", "acustic", "acoustic", "concierto", "unplugged"]


def itunes(term):
    def fetch():
        for attempt in range(4):
            wait = 3.1 - (time.time() - LAST[0])
            if wait > 0:
                time.sleep(wait)
            LAST[0] = time.time()
            try:
                url = "https://itunes.apple.com/search?" + urllib.parse.urlencode(
                    {"term": term, "entity": "song", "limit": 25, "country": "es"})
                return json.loads(get(url)).get("results", [])
            except Exception as ex:
                print("  ! itunes", ex, file=sys.stderr)
                time.sleep(12 * (attempt + 1))
        return None
    name = "it_" + re.sub(r"[^a-z0-9]+", "_", norm(term))[:120] + ".json"
    v = cached(name, fetch)
    if v is None:
        os.remove(os.path.join(CACHE, name))
        return []
    return v


def it_matches(s, results):
    want = norm(clean_title(s["title"]))
    arts = main_artists(s["artist"])
    good = []
    for r in results:
        got = norm(clean_title(r.get("trackName", "")))
        if not got:
            continue
        sim = SequenceMatcher(None, want, got).ratio()
        if want and (want in got or got in want) and min(len(want), len(got)) >= 4:
            sim = max(sim, 0.9)
        ra = norm(r.get("artistName", ""))
        art = 1 if arts[0] and (arts[0] in ra or ra in arts[0]) else 0
        full = norm(r.get("trackName", "") + " " + r.get("collectionName", ""))
        bad = any(b in full and b not in norm(s["title"]) for b in BAD)
        # regrabaciones con invitados que no estaban en el original: "Volverá (Con Alejandro Sanz)"
        if re.search(r"[\(\[](con|with) ", r.get("trackName", ""), re.I) and not re.search(r"\b(con|with)\b", s.get("raw_title", s["title"]), re.I):
            bad = True
        if sim >= 0.8 and art and not bad:
            good.append(r)
    return good


# ---------------- YouTube ----------------
def yt_search(q):
    for attempt in range(3):
        try:
            h = get("https://www.youtube.com/results?search_query=" + urllib.parse.quote(q))
            ids = []
            for m in re.finditer(r'"videoId":"([A-Za-z0-9_-]{11})"', h):
                if m.group(1) not in ids:
                    ids.append(m.group(1))
            return ids[:8]
        except Exception:
            time.sleep(2)
    return []


def oembed(vid):
    try:
        return json.loads(get("https://www.youtube.com/oembed?format=json&url=" +
                              urllib.parse.quote("https://www.youtube.com/watch?v=" + vid)))
    except Exception:
        return None  # no se puede poner en una web o no existe


def yt_score(s, meta):
    t = norm(meta.get("title", ""))
    au = norm(meta.get("author_name", ""))
    tw = [w for w in norm(clean_title(s["title"])).split() if len(w) > 1] or norm(s["title"]).split()
    aw = [w for w in main_artists(s["artist"])[0].split() if len(w) > 2]
    sc = 0
    if tw and all(w in t for w in tw): sc += 4
    elif any(w in t for w in tw): sc += 1
    if aw and any(w in t or w in au for w in aw): sc += 2
    if aw and all(w in au for w in aw): sc += 2          # canal del propio artista
    if "vevo" in au or au.endswith(" topic") or "official" in t or "oficial" in t or "videoclip" in t: sc += 1
    if any(b in t for b in ["reaction", "reaccion", "cover", "karaoke", "tutorial", "acordes", "letra", "lyrics",
                            "en directo", "live", "directo", "concierto", "8d", "slowed", "sped up", "tributo"]): sc -= 4
    return sc


def youtube(s):
    def fetch():
        q = f'{main_artists(s["artist"])[0]} {clean_title(s["title"])} videoclip oficial'
        cands = []
        for vid in yt_search(q):
            meta = oembed(vid)
            if meta:
                cands.append((yt_score(s, meta), vid, meta.get("title", ""), meta.get("author_name", "")))
        cands.sort(key=lambda c: -c[0])
        return cands
    cands = cached("yt_" + re.sub(r"[^a-z0-9]+", "_", key(s))[:120] + ".json", fetch)
    good = [c for c in cands if c[0] >= 5][:3]
    return [c[1] for c in good], [f"{c[0]} | {c[3]} | {c[2]}" for c in (good or cands[:2])]


# ---------------- unir ----------------
def merge():
    indie = indie_artists()
    by = {}
    order = []
    for s in base_songs() + apple_lists() + spotify_lists():
        if norm(clean_title(s["title"])) in SKIP:
            continue
        k = key(s)
        if k in by:
            o = by[k]
            o["src"] = sorted(set(o["src"]) | set(s["src"]))
            if s.get("spid") and not o.get("spid"): o["spid"] = s["spid"]
            continue
        s = dict(s)
        by[k] = s
        order.append(k)
    out = [by[k] for k in order]
    for s in out:
        if "tag" not in s:
            s["tag"] = "indie" if any(a in indie for a in [x.lower() for x in re.split(r"\s*&\s*", s["artist"])]) or any("indie" in x.lower() for x in s["src"]) else "pop"
    return out


def same_title_other_artist(songs):
    """Si un título de tus listas sale con dos artistas (versión o tributo), se queda el más antiguo.
    Las canciones elegidas a mano no se tocan: "Bailando" de Alaska y la de Enrique Iglesias son distintas."""
    by = {}
    for s in songs:
        if not s["src"]:
            continue
        by.setdefault(norm(clean_title(s["title"])), []).append(s)
    drop = set()
    for t, group in by.items():
        if len(group) > 1:
            group.sort(key=lambda s: s["year"] or 9999)
            for g in group[1:]:
                print(f"   versión repetida: {g['year']} {g['artist']} — {g['title']} (se queda {group[0]['year']} {group[0]['artist']})")
                drop.add(id(g))
    return [s for s in songs if id(s) not in drop]


def main():
    songs = merge()
    print("canciones únicas:", len(songs))
    # Spotify: fecha y previsualización
    with ThreadPoolExecutor(6) as ex:
        sp = list(ex.map(lambda s: spotify_track(s["spid"]) if s.get("spid") else None, songs))
    report = []
    for i, s in enumerate(songs):
        print(f"[{i + 1}/{len(songs)}] {s['artist']} — {s['title']}", flush=True)
        dates = []
        if sp[i] and sp[i].get("date"):
            dates.append(("spotify", sp[i]["date"]))
        if sp[i] and sp[i].get("sp"):
            s["sp"] = sp[i]["sp"]
        res = it_matches(s, itunes(f'{main_artists(s["artist"])[0]} {clean_title(s["title"])}'))
        if res:
            best = sorted(res, key=lambda r: (r.get("collectionType") != "Album", -SequenceMatcher(None, norm(clean_title(s["title"])), norm(r["trackName"])).ratio()))[0]
            # preferimos la versión más parecida que tenga previsualización
            withpv = [r for r in res if r.get("previewUrl")]
            if withpv:
                best = withpv[0]
                s["pv"], s["it"], s["st"] = best["previewUrl"], best["trackId"], "es"
            dates += [("itunes", r["releaseDate"][:10]) for r in res if r.get("releaseDate")]
        hand = s.get("year") if "tag" in s and not s["src"] else None   # año puesto a mano
        if s.get("src") and s.get("year") and s["src"][0].startswith("apple"):
            dates.append(("apple", f"{s['year']}-12-31"))
        found = min((d for _, d in dates), default=None)
        fy = int(found[:4]) if found else None
        k2 = (main_artists(s["artist"])[0], norm(clean_title(s["title"])))
        fix = YEAR_FIX.get(k2)
        if k2 in ARTIST_FIX:
            s["artist"] = ARTIST_FIX[k2]
        if fix:
            s["year"] = fix
        elif hand:
            if fy and abs(fy - hand) >= 1:
                report.append(f"   año a mano {hand} · fuentes {fy}: {s['artist']} — {s['title']}")
            s["year"] = hand
        else:
            s["year"] = fy
        s["yt"], s["_check"] = youtube(s)
    songs = [s for s in songs if s.get("year")]
    songs = same_title_other_artist(songs)
    songs = [s for s in songs if s["year"] >= 1980]
    songs.sort(key=lambda s: (s["year"], norm(s["artist"])))
    lines = []
    for i, s in enumerate(songs):
        o = {"id": i, "year": s["year"], "artist": s["artist"], "title": s["title"], "tag": s["tag"], "yt": s["yt"]}
        if s.get("src"): o["src"] = s["src"]
        for k in ("pv", "it", "st", "sp"):
            if s.get(k): o[k] = s[k]
        lines.append(json.dumps(o, ensure_ascii=False) + ",")
    head = ("// Catálogo generado con tools/build.py: año, artista, título, etiqueta (pop/indie), listas de origen (src),\n"
            "// vídeos de YouTube (alternativos por si alguno falla) y previsualizaciones de iTunes (pv/it/st) y Spotify (sp).\n")
    open(os.path.join(ROOT, "js", "songs.js"), "w", encoding="utf-8").write(head + "export const SONGS = [\n" + "\n".join(lines) + "\n];\n")
    json.dump(songs, open(os.path.join(CACHE, "built.json"), "w"), ensure_ascii=False, indent=1)
    print("\n".join(report))
    print("TOTAL", len(songs), "· sin YouTube:", sum(1 for s in songs if not s["yt"]),
          "· sin audio de 30 s:", sum(1 for s in songs if not s.get("pv") and not s.get("sp")),
          "· sin nada:", sum(1 for s in songs if not s["yt"] and not s.get("pv") and not s.get("sp")))


if __name__ == "__main__":
    main()
