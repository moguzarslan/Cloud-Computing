import boto3
import botocore
import os
from botocore.exceptions import NoCredentialsError, PartialCredentialsError
from dotenv import load_dotenv
import requests
from tempfile import NamedTemporaryFile


class S3Utils:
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

    def upload_file(self, file_path,s3_key):
        try:
            self.s3_client.upload_file(file_path, self.bucket_name, s3_key)
            #print(f"Uploaded {file_path} to s3://{self.bucket_name}/{s3_key}")
        except Exception as e:
            print(f"Error uploading {file_path}: {e}")

    def download_file(self, s3_key, local_path):
        try:
            self.s3_client.download_file(self.bucket_name, s3_key, local_path)
            #print(f"Downloaded s3://{self.bucket_name}/{s3_key} to {local_path}")
        except Exception as e:
            print(f"Error downloading {s3_key}: {e}")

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
            #print(f"❌ Error downloading image from URL: {e}")
            return False
        except Exception as e:
            #print(f"❌ Error uploading image to S3: {e}")
            return False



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
            #print(f"❌ Error renaming object in S3: {e}")
            return False

    def delete_object(self, s3_key):
        try:
            self.s3_client.delete_object(Bucket=self.bucket_name, Key=s3_key)
            #print(f"Deleted {s3_key} from s3://{self.bucket_name}")
        except Exception as e:
            #print(f"Error deleting {s3_key}: {e}")
            return

