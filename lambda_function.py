import json

import json
import boto3
from urllib.parse import unquote_plus

s3 = boto3.client('s3')
sns = boto3.client('sns')

# Replace with your SNS topic ARN
TOPIC_ARN = "arn:aws:sns:us-east-1:376465607757:fileUploadNotifications1"

def lambda_handler(event, context):
    print("Received event:", json.dumps(event))

    if "Records" not in event:
        return {"statusCode": 400, "body": json.dumps("No Records in event")}

    try:
        record = event['Records'][0]
        bucket = record['s3']['bucket']['name']
        file_key = unquote_plus(record['s3']['object']['key'])
        print(f"Bucket: {bucket}, File: {file_key}")

        # Determine file type
        file_type = file_key.split('.')[-1] if '.' in file_key else 'unknown'

        # Add tag to the uploaded file
        s3.put_object_tagging(
            Bucket=bucket,
            Key=file_key,
            Tagging={
                'TagSet': [
                    {'Key': 'Type', 'Value': file_type}
                ]
            }
        )
        print("Tagging added successfully.")

        # Send SNS notification
        sns.publish(
            TopicArn=TOPIC_ARN,
            Subject="File Upload Notification",
            Message=f"File '{file_key}' uploaded to bucket '{bucket}' and tagged as '{file_type}'."
        )
        print("SNS notification sent.")

        return {"statusCode": 200, "body": json.dumps("Success")}

    except Exception as e:
        print("Error:", str(e))
        return {"statusCode": 500, "body": json.dumps(str(e))}

        
