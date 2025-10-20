import scrapy
from ..items import EpisodeItem

class SoloLevelingSpider(scrapy.Spider):
    name = "solo_leveling"
    allowed_domains = ["tvmaze.com"]
    start_urls = ["https://www.tvmaze.com/shows/64632/solo-leveling/episodes"]

    custom_settings = {
        "DEFAULT_REQUEST_HEADERS": {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36",
            "Accept-Language": "en",
        },
        "DOWNLOAD_DELAY": 0.8,
    }

    def start_requests(self):
        # list of characters
        characters_url = "https://www.tvmaze.com/shows/64632/solo-leveling/characters"
        yield scrapy.Request(characters_url, callback=self.parse_characters)

    def parse_characters(self, response):
        """Pobiera listę wszystkich postaci raz i zapisuje do self.characters"""
        self.characters = [
            c.strip() for c in response.css("a[href*='/characters/']::text").getall() if c.strip()
        ]
        self.logger.info(f"found {len(self.characters)} characters")

        # episodes
        yield scrapy.Request(
            "https://www.tvmaze.com/shows/64632/solo-leveling/episodes",
            callback=self.parse_episodes,
        )

    def parse_episodes(self, response):
        episodes = response.css("article.episode-row")
        self.logger.info(f"found {len(episodes)} eps")

        for ep in episodes:
            number = ep.css("div.small-1.cell.center::text").get()
            title = ep.css("div.small-4.medium-6.cell a::text").get()
            rating = ep.css("div.rate span::text").get()
            link = ep.css("div.small-4.medium-6.cell a::attr(href)").get()

            if not link:
                continue

            item = EpisodeItem()
            item["number"] = number.strip() if number else ""
            item["title"] = title.strip() if title else ""
            item["rating"] = rating.strip() if rating else ""
            item["characters"] = self.characters  

            yield response.follow(response.urljoin(link), callback=self.parse_episode, meta={"item": item})

    def parse_episode(self, response):
        """get description"""
        item = response.meta["item"]
        desc = response.css("#general-information > article > article > p::text").getall()
        item["description"] = " ".join([d.strip() for d in desc if d.strip()])
        yield item
