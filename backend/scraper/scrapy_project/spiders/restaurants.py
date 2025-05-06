import json
from scrapy.spiders import CrawlSpider, Rule
from scrapy.linkextractors import LinkExtractor

from scrapy_project.items import RestaurantItem

class RestaurantsSpider(CrawlSpider):
    """
    A spider to scrape restaurant information from Tabelog.
    Used CrawlSpider to follow links and extract data.
    """
    name = "restaurants"
    allowed_domains = ["tabelog.com"]
    start_urls = [
        # Top lunch restaurants in Aichi
        "https://tabelog.com/aichi/rstLst/lunch/?LstCosT=2&RdoCosTp=1"
    ]

    rules = [
        # Restaurant list pages
        Rule(LinkExtractor(allow=r'/\w+/rstLst/lunch/\d/')),
        # Restaurant detail pages
        Rule(LinkExtractor(allow=r'/\w+/A\d+/A\d+/\d+/$'), callback='parse_restaurant'),
    ]

    def parse(self, response):
        pass

    def parse_restaurant(self, response):
        """
        Parse restaurant details.
        """
        # Tabelog provides restaurant information in JSON-LD format
        json_ld = response.css('script[type="application/ld+json"]::text').get()
        data = json.loads(json_ld)

        item = RestaurantItem(
            id=data['@id'],
            name=data['name'],
            genre=data['servesCuisine'],
            address=data['address']['addressRegion'] + data['address']['addressLocality'] + data['address']['streetAddress'],
            latitude=data['geo']['latitude'],
            longitude=data['geo']['longitude'],
            phone=data['telephone'],
            rating=data['aggregateRating']['ratingValue'],
            rating_count=data['aggregateRating']['ratingCount'],
        )
        yield item
