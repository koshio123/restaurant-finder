# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy


class ScrapyProjectItem(scrapy.Item):
    # define the fields for your item here like:
    # name = scrapy.Field()
    pass


class RestaurantItem(scrapy.Item):
    """
    An item representing a restaurant.
    """
    # Basic information
    id = scrapy.Field()  # Equals to URL
    name = scrapy.Field()
    genre = scrapy.Field()
    # Location information
    address = scrapy.Field()
    latitude = scrapy.Field()
    longitude = scrapy.Field()
    # Contact information
    phone = scrapy.Field()
    # Review information
    rating = scrapy.Field()
    rating_count = scrapy.Field()


class ReviewItem(scrapy.Item):
    """
    An item representing a review of a restaurant.
    """
    # Basic information
    id = scrapy.Field()  # Equals to URL
    restaurant_id = scrapy.Field()
    # Review information
    rating = scrapy.Field()
    review_text = scrapy.Field()
    review_date = scrapy.Field()