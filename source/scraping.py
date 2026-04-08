from get_links import get_links
from all_links import all_links

import requests
from bs4 import BeautifulSoup
import time
import pandas as pd

headers = {
    "User-Agent": "Mozilla/5.0"
}

#Creamos la función para extraer los datos
def scrape_game(url):
    try:
        res = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(res.text, "html.parser")

        #Título
        titulo = soup.select_one("#appHubAppName")
        if not titulo:
            return None

        #Precio
        precio = soup.find("div", {"class": "game_purchase_price"})

        #Fecha
        fecha = soup.find("div", {"class": "date"})

        #Desarrollador y editor
        dev = None
        pub = None

        details = soup.select("div#developers_list a")
        if details:
            dev = ", ".join([d.text for d in details])

        publisher = soup.select("div.summary.column a")
        if publisher:
            pub = ", ".join([p.text for p in publisher])

        #Valoración y nº reseñas
        reviews = soup.find("span", {"class": "game_review_summary"})
        num_reviews = soup.find("span", {"class": "responsive_hidden"})

        valoracion = reviews.text if reviews else None
        num_reseñas = num_reviews.text if num_reviews else None

        #Género
        generos = []
        for g in soup.select("div.details_block a[href*='genre']"):
            generos.append(g.text.strip())

        #Tags
        tags = []
        for t in soup.select("a.app_tag"):
            tags.append(t.text.strip())

        #Plataformas
        plataformas = []
        if soup.find("span", {"class": "platform_img win"}):
            plataformas.append("Windows")
        if soup.find("span", {"class": "platform_img mac"}):
            plataformas.append("Mac")
        if soup.find("span", {"class": "platform_img linux"}):
            plataformas.append("Linux")

        return {
            "titulo": titulo.text.strip() if titulo else None,
            "precio": precio.text.strip() if precio else None,
            "fecha": fecha.text.strip() if fecha else None,
            "desarrollador": dev,
            "editor": pub,
            "valoracion": valoracion,
            "num_reseñas": num_reseñas,
            "generos": ", ".join(generos) if generos else None,
            "tags": ", ".join(tags) if tags else None,
            "plataformas": ", ".join(plataformas) if plataformas else None,
            "url": url
        }

    except Exception as e:
        print("Error en:", url, e)
        return None

#Aplicamos el scraping a los 100 videojuegos
data = []

for i, link in enumerate(all_links):
    print(f"{i+1}/100 -> {link}")
    
    game = scrape_game(link)
    if game:
        data.append(game)
    
    time.sleep(2)  #Muy importante

#Guardamos el dataset
df = pd.DataFrame(data)
df.to_csv("steam_games_100.csv", index=False)