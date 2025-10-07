import logging

# Disable logs to get a clear terminal view
logging.getLogger('boto3').setLevel(logging.CRITICAL)
logging.getLogger('botocore').setLevel(logging.CRITICAL)
logging.getLogger('scrapy').propagate = False
logging.getLogger('s3transfer').setLevel(logging.CRITICAL)
logging.getLogger('urllib3').setLevel(logging.CRITICAL)

import os
from scrapy.crawler import CrawlerProcess
from scrapy.utils.project import get_project_settings
from s3_utils import S3Utils
from rekognition_utils import RekognitionUtils
from dotenv import load_dotenv
from urllib.parse import urlparse
from imageScraper.imageScraper.spiders.image import ImageSpider
from tqdm import tqdm

# Loading environment variables
load_dotenv()

def run_spider():
    process = CrawlerProcess(get_project_settings())
    process.crawl(ImageSpider)
    process.start()

# Getting url from the user
url = input(f"Please enter a url to scrap emotions: ").strip()
url_domain = urlparse(url).netloc

# Get URLs from user
ImageSpider.start_urls= [url]
ImageSpider.visit_links = False

# Extracting images
run_spider()
s3_utils = S3Utils()
imageUrls = ImageSpider.unique_images

# Uploading images to s3
print("Uploading images")
for i in tqdm(range(len(imageUrls)),position=0,leave=True):
    s3_utils.upload_image_from_url(imageUrls[i],f"{url_domain}/scrapped/image_{i}")

rekognition_utils = RekognitionUtils()

# Analyze emotion for each image and update s3 bucket accordingly
print("Analyzing images for dominant emotion detection \n")
for i in tqdm(range(len(ImageSpider.unique_images)),position=0,leave=True):
    result = rekognition_utils.analyze_faces_s3(bucket_name=os.getenv('AWS_S3_BUCKET_NAME'), s3_key=f"{url_domain}/scrapped/image_{i}")
    if result == "NO_FACE" or result == "ERROR" :
        s3_utils.delete_object(f'{url_domain}/scrapped/image_{i}')
    else:
        s3_utils.rename_s3_object(f"{url_domain}/scrapped/image_{i}",f"{url_domain}/{result}/image_{i}")
print("Analysis done.")
print("Images categorized according to dominant emotion in S3 bucket.")
