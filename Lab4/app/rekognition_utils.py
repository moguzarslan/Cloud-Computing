import boto3
import os
from dotenv import load_dotenv
from collections import Counter



class RekognitionUtils:

    def __init__(self):
        load_dotenv()
        self.rekognition = boto3.client(
            'rekognition',
            region_name=os.getenv('AWS_REGION'),
            aws_access_key_id=os.getenv('AWS_ACCESS_KEY_ID'),
            aws_secret_access_key=os.getenv('AWS_SECRET_ACCESS_KEY'),
            aws_session_token=os.getenv('AWS_SESSION_TOKEN')
        )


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

            #print(f"🧠 Average Emotion: {avg_emotion}")
            return avg_emotion

        except Exception as e:
            return "ERROR"

