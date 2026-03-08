
class Wallpaper:
    def __init__(self, query: str, url: str = "", title: str = "", image: str = ""):
        self.query = query
        self.url = url
        self.title = title
        self.image = image

    def __str__(self):
        return f"{self.title} - {self.url} - {self.image}"

    def to_dict(self):
        return {
            "query": self.query,
            "url": self.url,
            "title": self.title,
            "image": self.image,
        }
