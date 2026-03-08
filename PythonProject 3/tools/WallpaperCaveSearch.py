import bs4
import requests

from models import Wallpaper


def search_wallpapers(query: str) -> list[Wallpaper]:
    response = requests.get(
        url=f"https://wallpapercave.com/search",
        params={
            "q": query
        },
        headers={
            "User-Agent": "Mozilla/5.0 (X11; Linux x86_64; rv:147.0) Gecko/20100101 Firefox/147.0"
        }
    )
    wallpapers = []
    soup = bs4.BeautifulSoup(response.text, "html.parser")
    all_as = soup.select("#suwp a")
    
    for a in all_as:
        img = a.find("img")
        if img:
            wallpapers.append(Wallpaper(
                query=query, 
                url="https://wallpapercave.com" + a.get("href"), 
                title=img.get("alt"),
                image="https://wallpapercave.com" + img.get("src")
            ))

    return wallpapers
