import json
from urllib.parse import urlparse, urlunparse
from scrapy.spiders import CrawlSpider, Rule
from scrapy.linkextractors import LinkExtractor

from scrapy_project.items import RestaurantItem, ReviewItem


def remove_query_params(links):
    """
    Remove query parameters from URLs in the links."""
    for link in links:
        parsed = urlparse(link.url)
        link.url = urlunparse(parsed._replace(query=""))
    return links


class ReviewsSpider(CrawlSpider):
    """
    A spider to scrape reviews of restaurants from Tabelog.
    Used CrawlSpider to follow links and extract data.
    """
    name = "reviews"
    allowed_domains = ["tabelog.com"]
    start_urls = [
        # Top lunch restaurants in Aichi
        "https://tabelog.com/aichi/rstLst/lunch/?LstCosT=2&RdoCosTp=1"
    ]

    rules = [
        # Restaurant list pages
        Rule(LinkExtractor(allow=r'https://tabelog.com/aichi/rstLst/lunch/\d/')),
        # Restaurant detail pages
        Rule(LinkExtractor(allow=r'https://tabelog.com/aichi+/A\d+/A\d+/\d+/$')),
        # Review list pages
        Rule(LinkExtractor(allow=r'https://tabelog.com/aichi+/A\d+/A\d+/\d+/dtlrvwlst/$')),
        # Review detail pages
        # Use canonicalize+True and process_links to remove duplicate URLS with different query parameters
        Rule(LinkExtractor(allow=r'https://tabelog.com/aichi+/A\d+/A\d+/\d+/dtlrvwlst/B\d+/', canonicalize=True), callback='parse_review', process_links=remove_query_params),
    ]

    def parse_review(self, response):
        """
        Parse review details.
        """
        # Restaurant information is in JSON-LD format
        json_ld = response.css('script[type="application/ld+json"]::text').get()
        data = json.loads(json_ld)
        id = data['@id']

        # Extract review information
        text = response.css('.rvw-item__rvw-comment').xpath('string()').get().strip()
        rating = response.css('.rvw-item__ratings-item b::text').get()
        date = response.css('.rvw-item__single-date span::text').get()

        item = ReviewItem(
            id=response.url,
            restaurant_id=id,
            rating=rating,
            review_text=text,
            review_date=date,
        )
        yield item
