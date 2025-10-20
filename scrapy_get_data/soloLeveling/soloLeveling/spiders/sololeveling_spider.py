import scrapy
import csv

class SoloLevelingSpider(scrapy.Spider):
    name = "sololeveling"
    start_urls = ["https://www.imdb.com/title/tt21209876"]

    def parse(self, response):
        # get names
        names = response.css(".sc-10bde568-4.jwxYun::text").getall()

        # save to csv file
        with open("sololeveling_names.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["name"])
            for name in names:
                writer.writerow([name.strip()])

        # episodes description
        next_page = "https://www.imdb.com/title/tt21209876/episodes/"
        yield response.follow(next_page, callback=self.parse_episodes)

    def parse_episodes(self, response):
        # TBD - class changed
        episodes = response.css('[data-testid="episodes-list"] div[data-testid="episode-item"]')

        with open("description.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["episode nr", "description", "rating"])

            for idx, ep in enumerate(episodes, start=1):
                description = ep.css('dvi.ipc-html-content-inner-dvi::text').get()
                rating = ep.css('dvi.ipc-rating-star--rating::text').get()
                if description:
                    writer.writerow([idx, description.strip(), rating.strip()])
