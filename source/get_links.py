import requests
from bs4 import BeautifulSoup

headers = {"User-Agent": "Mozilla/5.0"}

def get_links(page):
    url = f"https://store.steampowered.com/search/?page={page}"
    
    try:
        res = requests.get(url, headers=headers, timeout=10)
        res.raise_for_status()  # error si falla
        
        soup = BeautifulSoup(res.text, "html.parser")

        links = []
        for a in soup.select("a.search_result_row"):
            links.append(a.get("href"))

        return links

    except requests.exceptions.RequestException as e:
        print("Error en página", page, ":", e)
        return []