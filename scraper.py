import requests
from bs4 import BeautifulSoup

def extraire_liens_wiki(url):
    """Retourne une liste de liens internes Wikipédia à partir d'une page."""
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (compatible; ScrapWikiBot/1.0; +https://discord.com)"
        }

        r = requests.get(url, headers=headers, timeout=5)
        r.raise_for_status()

        soup = BeautifulSoup(r.text, "html.parser")

        liens = []
        for a in soup.select("a[href^='/wiki/']"):
            href = a.get("href")
            if ":" in href:
                continue
            liens.append("https://fr.wikipedia.org" + href)

        liens = list(dict.fromkeys(liens))

        return liens

    except Exception as e:
        return f"Erreur: {e}"
