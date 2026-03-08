from .WallpaperCaveSearch import search_wallpapers as search_wallpapers_find

from models import Wallpaper


def search_wallpapers(query: str) -> list[Wallpaper]:
    wallpapers = search_wallpapers_find(query)


    return wallpapers