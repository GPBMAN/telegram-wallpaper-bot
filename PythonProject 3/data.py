
import json

from models import Wallpaper
from utils import string_to_uuid


def save_wallpapers(wallpapers: list[Wallpaper]):
    with open("wallpapers.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    data.update({
        string_to_uuid(wallpaper.url): wallpaper.to_dict()
        for wallpaper in wallpapers
    })

    with open("wallpapers.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


def get_wallpaper(wallpaper_id: str) -> Wallpaper:
    with open("wallpapers.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    result = data.get(wallpaper_id)

    if result:
        return Wallpaper(**result)

    return result


def save_query(query: str):
    with open("queries.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    data.update({string_to_uuid(query): query})

    with open("queries.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


def get_query(query_id: str) -> Wallpaper:
    with open("queries.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    result = data.get(query_id)
    return result
