import scrapy
from urllib.parse import urljoin

class ImageSpider(scrapy.Spider):
    name = 'image'
    allowed_domains = ['www.upc.edu']
    start_urls = ['http://www.upc.edu/']
    unique_images = []
    links = []
    visit_links = True  # <-- Change this to False if you want to visit only the start_urls

    def parse(self, response):
        # Extract image URLs
        for img in response.css("img"):
            image_src = img.attrib.get('src') or img.attrib.get('data-src')  # Fallback to 'data-src'
            if image_src is not None:
                full_image_url = urljoin(response.url, image_src)
                if full_image_url not in self.unique_images:
                    self.unique_images.append(full_image_url)
                yield {
                    'img_url': full_image_url,
                    'appears_url': response.url,
                }
        self.links.append(response.url)

        # Follow links only if visit_links is True
        if self.visit_links:
            for link in response.css("a[href]"):
                link_href = link.attrib.get('href')
                if link_href and link_href.startswith('https://'):  # Validating full link
                    yield response.follow(link_href, callback=self.parse)


    def closed(self, cause):
        self.unique_images.sort()
        print(self.unique_images)