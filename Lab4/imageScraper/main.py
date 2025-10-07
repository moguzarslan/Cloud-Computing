from scrapy import cmdline

#Use -O instead of -o to overwrite the file and not append to it
cmdline.execute("scrapy crawl image -O image.json".split())