# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy

class EpisodeItem(scrapy.Item):
    number = scrapy.Field()
    title = scrapy.Field()
    rating = scrapy.Field()
    description = scrapy.Field()
    characters = scrapy.Field()
