# Catálogo base de HitsMovidón: éxitos del pop español desde 1980 (sin clásicos tipo Raphael).
# año|artista|título|etiqueta   (etiqueta: pop o indie; "indie" = indie y nuevas voces)
# El año es el del lanzamiento del single o del disco original. tools/build.py lo compara con iTunes
# y avisa de las diferencias. Las canciones de tus listas de Apple Music y Spotify se añaden en build.py.
RAW = """
1980|Radio Futura|Enamorado de la moda juvenil|pop
1980|Nacha Pop|La chica de ayer|pop
1980|Miguel Ríos|Santa Lucía|pop
1980|Orquesta Mondragón|Viaje con nosotros|pop
1981|Mecano|Hoy no me puedo levantar|pop
1981|Los Secretos|Déjame|pop
1982|Alaska y los Pegamoides|Bailando|pop
1982|Mecano|Me colé en una fiesta|pop
1982|Mecano|Perdido en mi habitación|pop
1983|Mecano|Barco a Venus|pop
1983|Loquillo y Trogloditas|Cadillac solitario|pop
1983|Golpes Bajos|Malos tiempos para la lírica|pop
1983|Tino Casal|Embrujada|pop
1984|Alaska y Dinarama|Ni tú ni nadie|pop
1984|Radio Futura|Escuela de calor|pop
1984|Gabinete Caligari|Cuatro rosas|pop
1984|La Unión|Lobo hombre en París|pop
1984|Miguel Bosé|Amante bandido|pop
1985|Hombres G|Devuélveme a mi chica|pop
1985|Hombres G|Venezia|pop
1986|Mecano|Hijo de la luna|pop
1986|Mecano|Me cuesta tanto olvidarte|pop
1986|Duncan Dhu|Cien gaviotas|pop
1986|Alaska y Dinarama|A quién le importa|pop
1985|Hombres G|Marta tiene un marcapasos|pop
1986|Los Toreros Muertos|Yo no me llamo Javier|pop
1987|Héroes del Silencio|Héroe de leyenda|pop
1987|Gabinete Caligari|Camino Soria|pop
1987|Duncan Dhu|En algún lugar|pop
1988|Mecano|La fuerza del destino|pop
1988|Mecano|Mujer contra mujer|pop
1986|El Último de la Fila|Insurrección|pop
1988|Hombres G|Te quiero|pop
1990|La Guardia|Cuando brille el sol|pop
1988|Los Rebeldes|Mediterráneo|pop
1990|Modestia Aparte|Cosas de la edad|pop
1989|Hombres G|Voy a pasármelo bien|pop
1990|Radio Futura|Veneno en la piel|pop
1990|Héroes del Silencio|Entre dos tierras|pop
1990|Héroes del Silencio|Maldito duende|pop
1990|Azúcar Moreno|Bandido|pop
1991|Presuntos Implicados|Cómo hemos cambiado|pop
1991|Celtas Cortos|20 de abril|pop
1991|Mecano|El 7 de septiembre|pop
1991|Alejandro Sanz|Los dos cogidos de la mano|pop
1991|Amistades Peligrosas|Me haces tanto bien|pop
1991|Sergio Dalma|Bailar pegados|pop
1993|Los Rodríguez|Sin documentos|pop
1993|Alejandro Sanz|Si tú me miras|pop
1993|Los del Río|Macarena|pop
1993|Marta Sánchez|Desesperada|pop
1995|Alejandro Sanz|Mi soledad y yo|pop
1995|Ketama|No estamos lokos|pop
1996|Jarabe de Palo|La flaca|pop
1996|Ella Baila Sola|Amores de barra|pop
1996|Rosana|Lunas rotas|pop
1997|Alejandro Sanz|Corazón partío|pop
1997|Mónica Naranjo|Desátame|pop
1997|Dover|Devil Came to Me|indie
1998|Jarabe de Palo|Depende|pop
1998|La Oreja de Van Gogh|Cuéntame al oído|pop
1998|Los Planetas|Segundo premio|indie
1999|Estopa|Como Camarón|pop
1999|Estopa|La raja de tu falda|pop
1999|Café Quijano|La Lola|pop
2000|La Oreja de Van Gogh|La playa|pop
2000|Amaral|Cómo hablar|pop
2000|Alejandro Sanz|El alma al aire|pop
2001|Estopa|Partiendo la pana|pop
2002|Amaral|Sin ti no soy nada|pop
2002|David Bisbal|Ave María|pop
2002|Las Ketchup|Aserejé|pop
2002|Chenoa|Atrévete|pop
2003|La Oreja de Van Gogh|Rosas|pop
2003|Alejandro Sanz|No es lo mismo|pop
2003|El Canto del Loco|Volverá|pop
2003|Melendi|Sin noticias de Holanda|pop
2003|Fito y Fitipaldis|Soldadito marinero|pop
2004|Bebe|Malo|pop
2004|David Bisbal|Bulería|pop
2005|Amaral|El universo sobre mí|pop
2005|El Canto del Loco|Zapatillas|pop
2005|El Canto del Loco|Peter Pan|pop
2005|Pereza|Princesas|pop
2006|La Oreja de Van Gogh|Muñeca de trapo|pop
2006|La Quinta Estación|Me muero|pop
2007|Pereza|Lady Madrid|pop
2007|La Casa Azul|La revolución sexual|indie
2005|Melendi|Caminando por la vida|pop
2006|Nena Daconte|En qué estrella estará|pop
2008|Russian Red|Cigarettes|indie
2008|Lori Meyers|Alta fidelidad|indie
2009|David Bisbal|Esclavo de sus besos|pop
2009|Love of Lesbian|Club de fans de John Boy|indie
2009|Love of Lesbian|Allí donde solíamos gritar|indie
2009|Macaco|Moving|pop
2010|Pablo Alborán|Solamente tú|pop
2010|Malú|Blanco y negro|pop
2011|Pablo Alborán|Te he echado de menos|pop
2011|Amaral|Hacia lo salvaje|pop
2013|Izal|Agujeros de gusano|indie
2014|Pablo Alborán|Por fin|pop
2013|Leiva|Terriblemente cruel|indie
2014|Vetusta Morla|Golpe maestro|indie
2014|Enrique Iglesias|Bailando|pop
2018|Izal|Pausa|indie
2015|Álvaro Soler|El mismo sol|pop
2018|Manuel Carrasco|Qué bonito es querer|pop
2016|Álvaro Soler|Sofia|pop
2017|Rozalén|La puerta violeta|pop
2017|Pablo López|El patio|pop
2018|Carolina Durante|Cayetano|indie
2015|Izal|Pequeña gran revolución|indie
2018|Aitana|Teléfono|pop
2018|Rosalía|Malamente|pop
2018|Alfred y Amaia|Tu canción|pop
2018|Lola Índigo|Ya no quiero ná|pop
2018|Ana Guerra|Ni la hora|pop
2018|Aitana|Vas a quedarte|pop
2019|Amaia|El relámpago|indie
2019|Rosalía|Con altura|pop
2020|C. Tangana|Tú me dejaste de querer|pop
2020|Rigoberta Bandini|In Spain We Call It Soledad|indie
2021|Rigoberta Bandini|Ay mamá|indie
2022|Rosalía|Despechá|pop
2022|Chanel|SloMo|pop
2023|Blanca Paloma|Eaea|pop
2024|Nebulossa|Zorra|pop
2025|Melody|Esa diva|pop
1982|Radio Futura|La estatua del jardín botánico|pop
1983|Alaska y Dinarama|Rey del glam|pop
1985|Hombres G|Sufre mamón|pop
1986|Mecano|Cruz de navajas|pop
1986|Duncan Dhu|Esos ojos negros|pop
1988|Héroes del Silencio|Mar adentro|pop
1996|Ella Baila Sola|Lo echamos a suertes|pop
1997|Alejandro Sanz|Quisiera ser|pop
1998|La Oreja de Van Gogh|El libro|pop
1999|Estopa|Tu calorro|pop
1999|M-Clan|Carolina|pop
2000|Mónica Naranjo|Sobreviviré|pop
2001|David Civera|Dile que la quiero|pop
2001|Alex Ubago|Sin miedo a nada|pop
2005|Amaral|Días de verano|pop
2006|Fito y Fitipaldis|Por la boca vive el pez|pop
2008|La Oreja de Van Gogh|Jueves|pop
2008|El Canto del Loco|Besos|pop
1980|Miguel Bosé|Don Diablo|pop
1981|Leño|Maneras de vivir|pop
1982|Mecano|Maquillaje|pop
1984|Mecano|Ya viene el sol|pop
1984|Alaska y Dinarama|Cómo pudiste hacerme esto a mí|pop
1986|Gabinete Caligari|Al calor del amor en un bar|pop
1987|Radio Futura|La negra flor|pop
1987|Radio Futura|Annabel Lee|pop
1986|Duncan Dhu|Jardín de rosas|pop
1986|Los Toreros Muertos|Mi agüita amarilla|pop
1988|Mecano|Los amantes|pop
1988|Mecano|Un año más|pop
1988|El Último de la Fila|Como un burro amarrado en la puerta del baile|pop
1991|Alejandro Sanz|Pisando fuerte|pop
1991|Mecano|Una rosa es una rosa|pop
1991|Chimo Bayo|Así me gusta a mí|pop
1993|Héroes del Silencio|La sirena varada|pop
1995|Héroes del Silencio|Iberia sumergida|pop
1995|Enrique Iglesias|Experiencia religiosa|pop
1996|Rosana|El talismán|pop
1996|Ella Baila Sola|Cuando los sapos bailen flamenco|pop
1997|Alejandro Sanz|Amiga mía|pop
1997|Dover|Serenade|indie
1998|La Oreja de Van Gogh|Soñaré|pop
1999|Enrique Iglesias|Bailamos|pop
2018|Rosalía|Pienso en tu mirá|pop
2018|Rosalía|Di mi nombre|pop
2019|Rosalía|Aute Cuture|pop
2021|Rosalía|La Fama|pop
2022|Rosalía|Saoko|pop
2022|Rosalía|Bizcochito|pop
2025|Rosalía|Berghain|pop
"""

# Artistas que cuentan como "indie y nuevas voces" aunque vengan de otra lista.
INDIE_ARTISTS = """Los Planetas, Dover, La Casa Azul, Russian Red, Lori Meyers, Love of Lesbian, Supersubmarina, Izal, IZAL,
Vetusta Morla, Leiva, Carolina Durante, Rigoberta Bandini, Amaia, Viva Suecia, Arde Bogotá, Siloé, Shinova, Sidecars,
Sidonie, Carlos Sadness, Dani Fernández, Nil Moliner, Paula Mattheus, Veintiuno, Samuraï, La La Love You, MARLENA,
Noan, Vicco, DePol, Bombai, Marwán, Tu Otra Bonita, Enol, Marta Soto, Íñigo Quintero, Miss Caffeina, Carlos Ares, Barry B,
Ultraligera, Guitarricadelafuente, Ralphie Choo, rusowsky, Judeline, Alcalá Norte, Sanguijuelas del Guadiana, Niña Polaca,
La Maravillosa Orquesta del Alcohol, Ivan Ferreiro, Iván Ferreiro, Zahara, Cariño, Funambulista, Taburete, mafalda cardenal,
Paula Koops, Lérica, Álvaro De Luna, Sofia Ellar, Amatria, Javi Chapela, Gara Durán, Despistaos, Michael Foster, IZARO, Maig,
Jimena Amarillo, K!ngdom, La Plazuela, Baiuca, Éxtasis, Vera GRV"""


def songs():
    out = []
    for line in RAW.strip().splitlines():
        y, a, t, tag = line.split("|")
        out.append({"year": int(y), "artist": a, "title": t, "tag": tag, "src": []})
    return out


def indie_artists():
    return {x.strip().lower() for x in INDIE_ARTISTS.replace("\n", " ").split(",") if x.strip()}
