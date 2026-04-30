# Event-Driven Notification System on AWS

A serverless notification system built with AWS Lambda, SNS, and S3.

## What it does
- Triggers email and SMS notifications when a file is uploaded to S3
- Built with Python and boto3
- Uses AWS Lambda, SNS, SQS, S3 and IAM

## Services Used
- AWS Lambda
- Amazon SNS
- Amazon S3
- Amazon SQS (Dead Letter Queue)
- IAM

## How to deploy
1. Create IAM role with Lambda and SNS permissions
2. Create SNS topic and add email/SMS subscriptions
3. Deploy Lambda function with SNS_TOPIC_ARN environment variable
4. Attach S3 trigger to Lambda
5. Add SQS Dead Letter Queue
