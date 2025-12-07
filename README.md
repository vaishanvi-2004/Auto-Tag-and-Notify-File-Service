<h1 align="center">🚀 Serverless File Auto-Tagging & Notification System</h1>

<p align="center">
  <img src="https://img.shields.io/badge/AWS-Lambda-orange?logo=amazonaws&logoColor=white" />
  <img src="https://img.shields.io/badge/AWS-S3-blue?logo=amazonaws&logoColor=white" />
  <img src="https://img.shields.io/badge/AWS-SNS-purple?logo=amazonaws&logoColor=white" />
  <img src="https://img.shields.io/badge/CloudWatch-Logs-green?logo=amazonaws" />
  <img src="https://img.shields.io/badge/Python-3.9-yellow?logo=python&logoColor=white" />
</p>
# 🚀 Serverless File Auto-Tagging and Notification System

## 📌 Problem Statement
- Manually managing and categorizing files in cloud storage is time-consuming.  
- No automated notification when files are uploaded.  
- Difficult to track file types for cost analysis and organization.  

---

## ✅ Solution
This project implements a **serverless architecture** using AWS services that:  
- Automatically **tags files** uploaded to S3 with their file type.  
- Sends an **email notification** via SNS.  
- Uses **Lambda** for automation.  
- Logs all events to **CloudWatch** for monitoring.  

---

## 🏗️ Architecture
![Architecture Diagram](architecture.png)

1. User uploads a file to **Amazon S3**.  
2. S3 triggers a **Lambda function**.  
3. Lambda extracts file type, adds **object tags** in S3, and sends a message to **SNS**.  
4. **SNS** sends an email notification to subscribers.  
5. **CloudWatch** stores logs for monitoring.  

---

## ⚡ AWS Services Used
- **Amazon S3** → Storage and event trigger.  
- **AWS Lambda** → Auto tagging logic + SNS publishing.  
- **Amazon SNS** → Sends email notifications.  
- **Amazon CloudWatch** → Logs execution details.  

---

## 🔧 Implementation Steps
1. Create an **S3 bucket** with versioning enabled.  
2. Create an **SNS topic** and subscribe your email.  
3. Create an **IAM role** and attach `policy.json` (permissions for S3, SNS, CloudWatch).  
4. Deploy the **Lambda function** (`lambda_function.py`).  
5. Configure **S3 Event Notification** → trigger Lambda on file upload.  
6. Upload a file → Tag gets added in S3 → Email notification sent.  

---

## 📝 Sample Lambda Code
```python
import json
import boto3

s3 = boto3.client('s3')
sns = boto3.client('sns')

def lambda_handler(event, context):
    bucket = event['Records'][0]['s3']['bucket']['name']
    file_key = event['Records'][0]['s3']['object']['key']
    file_type = file_key.split('.')[-1]

    # Add tag to file
    s3.put_object_tagging(
        Bucket=bucket,
        Key=file_key,
        Tagging={'TagSet': [{'Key': 'Type', 'Value': file_type}]}
    )

    # Send SNS notification
    sns.publish(
        TopicArn='arn:aws:sns:us-east-1:376465607757:fileUploadNotifications1',
        Message=f'File {file_key} uploaded and tagged as {file_type}.',
        Subject='File Upload Notification'
    )

    return {
        'statusCode': 200,
        'body': json.dumps('File processed successfully!')
    }

📷 Demo
✔ S3 Auto-Tagging

Files uploaded to S3 show:

Tag:
Key: Type
Value: pdf / jpg / png

✔ SNS Email Notification

Subject: File Upload Notification
Message: File xyz.jpg uploaded and tagged.

✔ CloudWatch Logs

Lambda execution logs

Debugging information

Event success/failure logs

🚀 Benefits
Benefit	Description
Serverless	No servers, no maintenance
Fast Automation	Tags files instantly
Cost Efficient	Pay only for execution
Highly Scalable	Handles 1000+ uploads
Organized Storage	Auto-tagging improves file management
🔮 Future Enhancements

🔸 Detect file size, MIME type
🔸 Save upload history in DynamoDB
🔸 Use AI for content-based tagging
🔸 Add UI dashboard for tracking uploads



<h3 align="center">⭐ If you like this project, feel free to star this repository! ⭐</h3> ```
