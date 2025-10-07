# 2025-4-7
# Lab 4 Report

## Q41
In this task we learned about web scrapping package "scrapy" in python. Target was create a spyder which should scrap the images in the home page of [UPC](www.upc.edu).We made some additional research about the package and what spyder actually mean and find out that:

- **Spyder:** It is a class that defines how a website (or a set of websites) should be scraped. These spiders are the core of Scrapy's web crawling mechanism.

### ❌ Initial (Incorrect) Approach

To scrape the images, we first created a spider with the UPC homepage as the base URL.  
In the `parse` method, we extracted image URLs and aimed to control the crawling depth by setting:

```
DEPTH_LEVEL=1
```

in `settings.py`, so that the spider would stay only on the homepage and follow links up to one level deep.

In order to achieve this behavior and control the depth, we initially added the following line inside the `parse` method, based on the professor’s suggestion:

```python
self.links.append(response.url)
``` 

This line was intended to keep track of the visited URLs and allow the spider to proceed to the next depth level.

However, after testing the spider, we encountered an issue: despite adding that line, the spider was visiting only the homepage, and it was not following any of the links as expected.
Additionally, after processing the homepage, the crawling process stopped and returned an error.

After carefully analyzing the problem, we identified the root cause:
* The self.links list was never initialized in the class. 
* Without initializing self.links as an empty list, the spider couldn’t correctly append the visited URLs and manage the depth properly. 
* As a result, the spider was unable to follow links and the crawling process terminated immediately after the main page.


### ✅ Corrected Approach

After further debugging and research, we realized that the solution was simple:
We needed to explicitly initialize the list of visited links at the beginning of the class:

```python
Links = []
```
Once we added this initialization, the line:

```python
self.links.append(response.url)
```
started working as intended.
The spider correctly visited the homepage and also followed the links, reaching the depth level specified, and successfully scraped 2874 images from the UPC homepage and its first-level links.

### Further Improvement

To make the spider even more flexible and under control, we introduced a flag variable called visit_links inside the spider class.
This flag allows us to easily decide whether:
* To scrape only the main page, or 
* To also follow the links found on the homepage.

This improvement was especially important because setting `DEPTH_LIMIT = 0` (which means no depth limit) caused the spider to follow all possible links recursively without control.  
In larger websites, this could lead to the spider crawling an excessive number of pages unnecessarily, consuming time and resources.

By adding the `visit_links` flag, we gained explicit control over the crawling behavior, allowing us to limit the crawl **only to the main page when needed**, and avoid the risk of the spider going out of control.

Example usage:

```python 
visit_links = True # Follow links
```

### Conclusion

This task helped us understand how crucial it is to correctly define and initialize the data structures used in web scraping (such as self.links).
Missing such a structure caused the spider to ignore the depth limit and crawl only the homepage, without following any links.
Through debugging and careful analysis, we solved the issue by adding the necessary initialization and further enhanced the spider’s flexibility by introducing a control flag.

## Q421
In this task We focused on AWS Rekognition. We used the following image to test and understand how recognition system work:

<p align="center">
  <img src="img/task42/sample_image_for_task42.png" alt=" Sample image extracted from UPC main page">
</p>
<p align="center"><strong>Figure 1:</strong> Sample image extracted from <a href="https://upc.edu">UPC main page</a></p>

Following  was the rekognition applied version of this image:

<p align="center">
  <img id="figure-2" src="img/task42/aws_recognition_result_sample_image.png" alt=" Sample image rekognition result">
</p>
<p align="center"><strong>Figure 2:</strong> Sample image rekognition result</p>

As it is seen in the result it is not only able to recognize the person also the following properties:

- Gender
- Age
- Background
- Clothes

We also viewed the json file to understand the properties better
```
{
    "Labels": [
        {
            "Name": "Person",
            "Confidence": 99.03429412841797,
            "Instances": [
                {
                    "BoundingBox": {
                        "Width": 0.21605925261974335,
                        "Height": 0.8569340705871582,
                        "Left": 0.2544049620628357,
                        "Top": 0.14192628860473633
                    },
                    "Confidence": 99.03429412841797
                },
                {
                    "BoundingBox": {
                        "Width": 0.21370629966259003,
                        "Height": 0.8254086375236511,
                        "Left": 0.4505080282688141,
                        "Top": 0.17459136247634888
                    },
                    "Confidence": 98.97134399414062
                }
            ],
            "Parents": [],
            "Aliases": [
                {
                    "Name": "Human"
                }
            ],
            "Categories": [
                {
                    "Name": "Person Description"
                }
            ]
        },
        {
            "Name": "Female",
            "Confidence": 98.97134399414062,
            "Instances": [
                {
                    "BoundingBox": {
                        "Width": 0.21370629966259003,
                        "Height": 0.8254086375236511,
                        "Left": 0.4505080282688141,
                        "Top": 0.17459136247634888
                    },
                    "Confidence": 98.97134399414062
                }
            ],
            "Parents": [
                {
                    "Name": "Person"
                }
            ],
            "Aliases": [],
            "Categories": [
                {
                    "Name": "Person Description"
                }
            ]
        },
        {
            "Name": "Girl",
            "Confidence": 98.97134399414062,
            "Instances": [
                {
                    "BoundingBox": {
                        "Width": 0.21370629966259003,
                        "Height": 0.8254086375236511,
                        "Left": 0.4505080282688141,
                        "Top": 0.17459136247634888
                    },
                    "Confidence": 98.97134399414062
                }
            ],
            "Parents": [
                {
                    "Name": "Female"
                },
                {
                    "Name": "Person"
                }
            ],
            "Aliases": [],
            "Categories": [
                {
                    "Name": "Person Description"
                }
            ]
        },
        {
            "Name": "Teen",
            "Confidence": 98.97134399414062,
            "Instances": [
                {
                    "BoundingBox": {
                        "Width": 0.21370629966259003,
                        "Height": 0.8254086375236511,
                        "Left": 0.4505080282688141,
                        "Top": 0.17459136247634888
                    },
                    "Confidence": 98.97134399414062
                }
            ],
            "Parents": [
                {
                    "Name": "Person"
                }
            ],
            "Aliases": [],
            "Categories": [
                {
                    "Name": "Person Description"
                }
            ]
        },
        {
            "Name": "Lab",
            "Confidence": 97.41812896728516,
            "Instances": [],
            "Parents": [],
            "Aliases": [],
            "Categories": [
                {
                    "Name": "Medical"
                }
            ]
        },
        {
            "Name": "Clothing",
            "Confidence": 95.24365997314453,
            "Instances": [],
            "Parents": [],
            "Aliases": [
                {
                    "Name": "Apparel"
                }
            ],
            "Categories": [
                {
                    "Name": "Apparel and Accessories"
                }
            ]
        },
        {
            "Name": "T-Shirt",
            "Confidence": 95.24365997314453,
            "Instances": [],
            "Parents": [
                {
                    "Name": "Clothing"
                }
            ],
            "Aliases": [],
            "Categories": [
                {
                    "Name": "Apparel and Accessories"
                }
            ]
        },
        {
            "Name": "Architecture",
            "Confidence": 93.40064239501953,
            "Instances": [],
            "Parents": [],
            "Aliases": [],
            "Categories": [
                {
                    "Name": "Buildings and Architecture"
                }
            ]
        },
        {
            "Name": "Building",
            "Confidence": 93.40064239501953,
            "Instances": [],
            "Parents": [
                {
                    "Name": "Architecture"
                }
            ],
            "Aliases": [],
            "Categories": [
                {
                    "Name": "Buildings and Architecture"
                }
            ]
        },
        {
            "Name": "Hospital",
            "Confidence": 93.40064239501953,
            "Instances": [],
            "Parents": [
                {
                    "Name": "Architecture"
                },
                {
                    "Name": "Building"
                }
            ],
            "Aliases": [],
            "Categories": [
                {
                    "Name": "Medical"
                }
            ]
        },
        {
            "Name": "Accessories",
            "Confidence": 88.22480010986328,
            "Instances": [],
            "Parents": [],
            "Aliases": [
                {
                    "Name": "Accessory"
                }
            ],
            "Categories": [
                {
                    "Name": "Apparel and Accessories"
                }
            ]
        },
        {
            "Name": "Bag",
            "Confidence": 88.22480010986328,
            "Instances": [],
            "Parents": [],
            "Aliases": [],
            "Categories": [
                {
                    "Name": "Apparel and Accessories"
                }
            ]
        },
        {
            "Name": "Handbag",
            "Confidence": 88.22480010986328,
            "Instances": [
                {
                    "BoundingBox": {
                        "Width": 0.1015264093875885,
                        "Height": 0.5195494890213013,
                        "Left": 0.5721703171730042,
                        "Top": 0.48045051097869873
                    },
                    "Confidence": 88.22480010986328
                }
            ],
            "Parents": [
                {
                    "Name": "Accessories"
                },
                {
                    "Name": "Bag"
                }
            ],
            "Aliases": [],
            "Categories": [
                {
                    "Name": "Apparel and Accessories"
                }
            ]
        },
        {
            "Name": "Face",
            "Confidence": 84.79231262207031,
            "Instances": [],
            "Parents": [
                {
                    "Name": "Head"
                },
                {
                    "Name": "Person"
                }
            ],
            "Aliases": [],
            "Categories": [
                {
                    "Name": "Person Description"
                }
            ]
        },
        {
            "Name": "Head",
            "Confidence": 84.79231262207031,
            "Instances": [],
            "Parents": [
                {
                    "Name": "Person"
                }
            ],
            "Aliases": [],
            "Categories": [
                {
                    "Name": "Person Description"
                }
            ]
        },
        {
            "Name": "Laboratory",
            "Confidence": 82.40302276611328,
            "Instances": [],
            "Parents": [],
            "Aliases": [],
            "Categories": [
                {
                    "Name": "Medical"
                }
            ]
        },
        {
            "Name": "Clinic",
            "Confidence": 57.075164794921875,
            "Instances": [],
            "Parents": [],
            "Aliases": [],
            "Categories": [
                {
                    "Name": "Medical"
                }
            ]
        },
        {
            "Name": "Shop",
            "Confidence": 56.53059387207031,
            "Instances": [],
            "Parents": [],
            "Aliases": [],
            "Categories": [
                {
                    "Name": "Buildings and Architecture"
                }
            ]
        },
        {
            "Name": "Happy",
            "Confidence": 56.469337463378906,
            "Instances": [],
            "Parents": [
                {
                    "Name": "Face"
                },
                {
                    "Name": "Head"
                },
                {
                    "Name": "Person"
                }
            ],
            "Aliases": [],
            "Categories": [
                {
                    "Name": "Expressions and Emotions"
                }
            ]
        },
        {
            "Name": "Smile",
            "Confidence": 56.469337463378906,
            "Instances": [],
            "Parents": [
                {
                    "Name": "Face"
                },
                {
                    "Name": "Happy"
                },
                {
                    "Name": "Head"
                },
                {
                    "Name": "Person"
                }
            ],
            "Aliases": [],
            "Categories": [
                {
                    "Name": "Expressions and Emotions"
                }
            ]
        },
        {
            "Name": "Laundry",
            "Confidence": 55.9987907409668,
            "Instances": [],
            "Parents": [],
            "Aliases": [],
            "Categories": [
                {
                    "Name": "Home and Indoors"
                }
            ]
        }
    ],
    "LabelModelVersion": "3.0"
}
```

As it can be seen in the json there are some hierarchical structure for the objects it is found. For example for the object '*Happy*' below is the correspondent json: 
```
{
            "Name": "Happy",
            "Confidence": 56.469337463378906,
            "Instances": [],
            "Parents": [
                {
                    "Name": "Face"
                },
                {
                    "Name": "Head"
                },
                {
                    "Name": "Person"
                }
            ],
            "Aliases": [],
            "Categories": [
                {
                    "Name": "Expressions and Emotions"
                }
            ]
        }
```

As it is seen it has parents called *Face*, *Head*, *Person*, that are also ordered hierarchically (Face->Head->Person). This structure shows that AWS Rekognition actually can recognize the patterns in an ordered and structured way. 

Also there are some different objects proposed with the confidence values for the same part of the image as it is seen below:
```
  {
            "Name": "Laboratory",
            "Confidence": 82.40302276611328,
            "Instances": [],
            "Parents": [],
            "Aliases": [],
            "Categories": [
                {
                    "Name": "Medical"
                }
            ]
        },
        {
            "Name": "Clinic",
            "Confidence": 57.075164794921875,
            "Instances": [],
            "Parents": [],
            "Aliases": [],
            "Categories": [
                {
                    "Name": "Medical"
                }
            ]
        },
        {
            "Name": "Shop",
            "Confidence": 56.53059387207031,
            "Instances": [],
            "Parents": [],
            "Aliases": [],
            "Categories": [
                {
                    "Name": "Buildings and Architecture"
                }
            ]
        }
  ```
It is also interesting that there are different objects referring the same part of the image which is background with different confidences. This can also help the user for not losting the meaning and use it in different ways:

- **Prioritizing the Most Likely Label**
  - Rank labels based on confidence scores.

- **Multi-Label Classification**
  - Consider multiple labels instead of just one.

- **Threshold-Based Filtering**
  - Set a confidence threshold 

- **Contextual Decision-Making**
  - Favor labels that match the expected **category or domain**.

- **Asking for User Input (Human-in-the-Loop)**
  - If confidence values are **close**, ask the user for feedback.

- **Combining with Other Data Sources**
  - Cross-check labels with external metadata (e.g., location, past choices).

## Q422
In this task we needed to obtain rekognition codes with boto3 package in python. It was an pretty easy integration because code was ready. We just needed to create .env file to put following credentials:
- AWS_REGION
- AWS_ACCESS_KEY_ID
- AWS_SECRET_ACCESS_KEY
- AWS_SESSION_TOKEN

To obtain those information We used *AWS Details* tab in *AWS Academy Learner Lab*, It worked as expected, and We obtained a json just like the one We obtain using AWS rekognition web page. Below you can see the part of the comparison between two jsons

<div style="display: flex; justify-content: center;">
    <div style="text-align: center; margin-right: 10px;">
        <img src="img/task42/aws_rekognition_output_console.png" alt="Image 1" >
        <p>Console Output</p>
    </div>
    <div style="text-align: center;">
        <img src="img/task42/aws_rekognition_output_web.png" alt="Image 2" >
        <p>Web Output</p>
    </div>
</div>

As you can see all the attributes of the object *Person* is the same including their *BoundingBox* which helps us to identify where in the image AWS Rekognition find the object so these are basically the grey rectangles we saw in [Figure 2](#figure-2).

### Reflection:
This task helped me better understand how to interact programmatically with AWS Rekognition using the boto3 library.
One key takeaway was realizing how simple it is to replicate the functionality of the AWS Console directly in Python, allowing for full automation of image analysis workflows.

In a real-world scenario, using boto3 offers much more flexibility, as it allows integration of Rekognition directly into larger applications or pipelines, rather than manually analyzing each image via the AWS web interface.

### Problems Faced:
While doing this task We just faced a minor problem about my environment variables. Because in first try We forgot to put AWS_REGION to my environment variables and after the error message We identified the issue and add my correspondent region as an environment variable. Since code was ready We did not faced any problem with the code, everything worked smoothly.


## Q431 Emotion Scraper 
In this task we tried to create an application using what we learned from the tasks before. We preferred to use the followings:

- AWS Rekognition (label detection)
- Scrapy (image scrapping)
- AWS S3 Bucket (image storing)

We implemented an application name *Emotion Scraper*. It aims to scrap images from given url and process them to get dominant emotion and categorize them in database.

First let's start with the workflow:

### Workflow

1. **User Input**: The user enters a URL.
2. **Web Scraping**: The system extracts images from the webpage.
3. **Image Upload**: The images are uploaded to an AWS S3 bucket.
4. **Emotion Analysis**:
   - AWS Rekognition detects faces in each image in S3 bucket.
   - Determines the dominant emotion.
   - If no face is found, the image is deleted.
   - If an emotion is detected, the image is moved to a folder corresponding to the emotion (e.g., `/Happy/image_1`).

<p align="center">
  <img  src="img/appWorkflow/url_input.png" alt=" Asking user for url to scrap emotions">
</p>
<p align="center"><strong>Figure 3:</strong> Asking user for url to scrap emotions</p>

<p align="center">
  <img  src="img/appWorkflow/url_folder.png" alt="Folder contains the results of processed URL.">
</p>
<p align="center"><strong>Figure 4.1:</strong> Folder contains the results of processed URL.</p>

<p align="center">
  <img  src="img/appWorkflow/emotions_folder.png" alt="Images categorized by emotions">
</p>
<p align="center"><strong>Figure 4.2:</strong> Images categorized by emotions</p>

<p align="center">
  <img  src="img/appWorkflow/happy_folder.png" alt="Happy images application found.">
</p>
<p align="center"><strong>Figure 4.3:</strong> Happy images application found.</p>

### How does it work
Application mainly consists 3 classes

- [emotion_scraper.py](https://github.com/CCBDA-UPC/2025-4-7/tree/main/app/emotion_scraper.py)
- [rekognition_utils.py](https://github.com/CCBDA-UPC/2025-4-7/tree/main/app/emotion_scraper.py)
- [s3_utils.py](https://github.com/CCBDA-UPC/2025-4-7/tree/main/app/emotion_scraper.py)

In both utility classes connection and integration with AWS Rekognition and S3 handled.


#### S3Utils Class

The `S3Utils` class provides a set of utility functions to interact with an Amazon S3 bucket using the **boto3** library. It allows users to upload, download, rename, and delete files from an S3 bucket, as well as upload images from URLs.

We chose to use AWS S3 as a storage solution for two main reasons:
* Scalability: S3 is designed to handle an unlimited number of files, making it ideal for applications where the number of images can grow quickly, especially when scraping large websites.
* Integration with AWS Rekognition: Rekognition natively integrates with S3, which simplifies the workflow. Rather than downloading images locally and re-uploading them for analysis, We can directly analyze images stored in S3, saving time and reducing storage overhead on the local machine.

Moreover, by organizing images into folders (e.g., /Happy/, /Sad/), S3 acts almost like a categorized database, making it easier to manage, search, and retrieve processed images in future applications.

##### Features
- **Initialization**: 
  - Loads environment variables (AWS credentials) from a `.env` file.
  - Establishes a connection to an S3 bucket.
```python
    def __init__(self):
    
        load_dotenv()

        try:
            self.bucket_name = os.getenv("AWS_S3_BUCKET_NAME")
            self.s3_client = boto3.client(
                    "s3",
                    region_name=os.getenv('AWS_REGION'),
                    aws_access_key_id=os.getenv('AWS_ACCESS_KEY_ID'),
                    aws_secret_access_key=os.getenv('AWS_SECRET_ACCESS_KEY'),
                    aws_session_token=os.getenv('AWS_SESSION_TOKEN')
                )

            print(f"Connected to S3 bucket: {self.bucket_name}")

        except (NoCredentialsError, PartialCredentialsError) as e:
            print(f"Error: {e}")
            raise
```


- **File Upload & Download**:
  -  Uploads a file from the local system to S3.
  -  Downloads a file from S3 to a local directory.
```python
    def upload_file(self, file_path,s3_key):
        try:
            self.s3_client.upload_file(file_path, self.bucket_name, s3_key)
            print(f"Uploaded {file_path} to s3://{self.bucket_name}/{s3_key}")
        except Exception as e:
            print(f"Error uploading {file_path}: {e}")

    def download_file(self, s3_key, local_path):
        try:
            self.s3_client.download_file(self.bucket_name, s3_key, local_path)
            print(f"Downloaded s3://{self.bucket_name}/{s3_key} to {local_path}")
        except Exception as e:
            print(f"Error downloading {s3_key}: {e}")
```            
- **Upload Image from URL**:
  - Fetches an image from a URL, stores it in a temporary file then uploads it to S3. After the upload it deletes the temporary file.
```python            
    def upload_image_from_url(self, image_url,s3_key):
        try:
            # Get the image from the URL
            response = requests.get(image_url, stream=True)
            response.raise_for_status()  # Raise an error if request fails

            # Create a temporary file to store the image
            with NamedTemporaryFile(delete=False) as temp_file:
                temp_file.write(response.content)
                temp_file_path = temp_file.name

            # Upload the temporary file to S3
            self.upload_file(temp_file_path,s3_key)

            # Clean up: remove the temporary file
            os.remove(temp_file_path)

            return True
        except requests.RequestException as e:
            print(f"❌ Error downloading image from URL: {e}")
            return False
        except Exception as e:
            print(f"❌ Error uploading image to S3: {e}")
            return False
```              

- **File Management**:
  - Renames (moves) an object within the S3 bucket. It is used for moving the processed image to the correspondent emotion directory.
  - Deletes a specified file from S3. It is used for deleting the images with errors or with no face detected.
```python            
    def rename_s3_object(self, old_key, new_key):
        try:
            # Copy the object to the new key
            self.s3_client.copy_object(
                Bucket=self.bucket_name,
                CopySource={'Bucket': self.bucket_name, 'Key': old_key},
                Key=new_key
            )

            # Delete the old object
            self.s3_client.delete_object(Bucket=self.bucket_name, Key=old_key)
            return True
        except Exception as e:
            print(f"❌ Error renaming object in S3: {e}")
            return False

    def delete_object(self, s3_key):
        try:
            self.s3_client.delete_object(Bucket=self.bucket_name, Key=s3_key)
            print(f"Deleted {s3_key} from s3://{self.bucket_name}")
        except Exception as e:
            print(f"Error deleting {s3_key}: {e}")

```

#### RekognitionUtils Class

The `RekognitionUtils` class provides an interface to Amazon Rekognition, a service for analyzing images. It is specifically designed to detect faces and analyze emotions in images stored in an S3 bucket.

##### Features

- **Initialization**:
  - Loads AWS credentials from environment variables.
  - Establishes a connection with Amazon Rekognition.
```python            
    def __init__(self):
        load_dotenv()
        self.rekognition = boto3.client(
            'rekognition',
            region_name=os.getenv('AWS_REGION'),
            aws_access_key_id=os.getenv('AWS_ACCESS_KEY_ID'),
            aws_secret_access_key=os.getenv('AWS_SECRET_ACCESS_KEY'),
            aws_session_token=os.getenv('AWS_SESSION_TOKEN')
        )
```

- **Face Analysis**:
    - Detects faces in an image stored in an S3 bucket.
    - Extracts emotions for each detected face.
    - Determines the **dominant** emotion based on confidence scores.
    - Returns `"NO_FACE"` if no faces are detected in the image.
    - Returns `"ERROR"` if an exception occurs during processing.
    - Else returns the most common dominant emotion across all detected faces.

```python            
    def analyze_faces_s3(self, bucket_name, s3_key):
        try:
            response = self.rekognition.detect_faces(
                Image={'S3Object': {'Bucket': bucket_name, 'Name': s3_key}},
                Attributes=['ALL']
            )

            face_details = response.get("FaceDetails", [])
            if not face_details:
                return "NO_FACE"


            # Collect dominant emotions for all faces
            dominant_emotions = []
            for face in face_details:
                emotions = face["Emotions"]
                major_emotion = max(emotions, key=lambda e: e["Confidence"])["Type"]
                dominant_emotions.append(major_emotion)

            # Find the most common dominant emotion
            avg_emotion = Counter(dominant_emotions).most_common(1)[0][0]

            print(f"🧠 Average Emotion: {avg_emotion}")
            return avg_emotion

        except Exception as e:
            return "ERROR"
```
#### emotion_scrapper.py
Finally this script automates the process of scraping images from a given URL, uploading them to an Amazon S3 bucket, and analyzing their dominant emotions using AWS Rekognition then categorize them correctly in S3 Bucket.
 
- **Web Scraping**:
  - Extracts images from a webpage using **Scrapy**.

```python            
def run_spider():
    process = CrawlerProcess(get_project_settings())
    process.crawl(ImageSpider)
    process.start()
```

- **Image Upload**:
  - Uploads scraped images to an S3 bucket.

```python
for i in tqdm(range(len(imageUrls)),position=0,leave=True):
    s3_utils.upload_image_from_url(imageUrls[i],f"{url_domain}/scrapped/image_{i}")
```

- **Facial Emotion Analysis**:
  - Uses AWS Rekognition to determine the most dominant emotion in each image. Then categorizes them correctly in S3 bucket
```python

for i in tqdm(range(len(ImageSpider.unique_images)),position=0,leave=True):
    result = rekognition_utils.analyze_faces_s3(bucket_name=os.getenv('AWS_S3_BUCKET_NAME'), s3_key=f"{url_domain}/scrapped/image_{i}")
    if result == "NO_FACE" or result == "ERROR" :
        s3_utils.delete_object(f'{url_domain}/scrapped/image_{i}')
    else:
        s3_utils.rename_s3_object(f"{url_domain}/scrapped/image_{i}",f"{url_domain}/{result}/image_{i}")
```

### Project Setup

We suggest to create a virtual environment to avoid conflicts with existing Python packages. 

To simplify the setup and ensure smooth deployment, the project includes two important configuration files:

#### 1. `.env` file – AWS Credentials Configuration

The `.env` file is used to securely store AWS credentials and configuration variables.

**Where to place it:**  
The `.env` file must be created **in the same directory as the `emotion_scraper.py` file** (inside the `/app/` folder).  
This ensures that the file is correctly loaded by the application using `load_dotenv()`.

**Security:**  
The `.env` file is explicitly included in the `.gitignore` file to prevent sensitive information from being pushed to version control.


#### 2. `requirements.txt` file – Dependency Management

All required Python libraries (such as `boto3`, `scrapy`, `python-dotenv`, `requests`, etc.) are listed in the `requirements.txt` file.  
To install all dependencies, the following command can be used:

```bash
pip install -r requirements.txt
```

This guarantees that the project runs with the exact same packages and versions across different environments, reducing potential setup errors.


### Problems Faced:
Here are the main problems We faced during the implementation:

- **Integration of S3 bucket:** We made a very basic mistake while trying to upload image to S3 bucket. In the code We was giving wrong bucket name to the function and as a result We had countless of access denied error. After We corrected the bucket name in the code everything worked smoothly.
- **Running ImageSpider from another directory:** In this last part, We had to do some additional research to find a way to run the spider programmatically outside of the standard Scrapy terminal command. Normally, Scrapy spiders are executed using a CLI command (e.g., scrapy crawl spidername), which directly launches the crawler engine. However, since my goal was to integrate the spider inside a larger Python application, We needed to control its execution within a Python script. After reviewing the Scrapy documentation and several online sources, We learned that Scrapy provides the CrawlerProcess class specifically for this purpose.
This approach allows me to start the spider inside the same Python environment and ensures that the spider still uses all project settings (such as depth level, pipelines, etc.) correctly. After several tries and modifications, We ended up with the following implementation in emotion_scraper.py: [emotion_scraper.py](https://github.com/CCBDA-UPC/2025-4-7/tree/main/app/emotion_scraper.py):
```python
def run_spider():
    process = CrawlerProcess(get_project_settings())
    process.crawl(ImageSpider)
    process.start()
```
