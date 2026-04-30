import boto3
import json
import os
import logging

logger = logging.getLogger()
logger.setLevel(logging.INFO)

sns = boto3.client('sns')
SNS_TOPIC_ARN = os.environ['SNS_TOPIC_ARN']

def send_notification(subject, message):
    response = sns.publish(
        TopicArn=SNS_TOPIC_ARN,
        Subject=subject,
        Message=message,
    )
    logger.info(f"Message sent: {response['MessageId']}")
    return response

def lambda_handler(event, context):
    logger.info(f"Event received: {json.dumps(event)}")
    records = event.get('Records', [])

    if records:
        source = records[0].get('eventSource', '')
        if source == 'aws:s3':
            record = records[0]
            bucket = record['s3']['bucket']['name']
            key = record['s3']['object']['key']
            action = record['eventName']
            send_notification(
                f"S3 Event: {action}",
                f"Bucket: {bucket}\nObject: {key}"
            )
        elif source == 'aws:dynamodb':
            record = records[0]
            table = record['eventSourceARN'].split('/')[1]
            action = record['eventName']
            send_notification(
                f"DynamoDB Event: {action}",
                f"Table: {table}\nOperation: {action}"
            )
    elif event.get('source') == 'aws.cloudwatch':
        detail = event.get('detail', {})
        alarm = detail.get('alarmName', 'Unknown')
        state = detail.get('state', {}).get('value', 'UNKNOWN')
        send_notification(
            f"CloudWatch Alarm: {alarm}",
            f"Alarm: {alarm}\nState: {state}"
        )
    else:
        logger.warning("Unknown event type")

    return {'statusCode': 200, 'body': 'Notification sent'}
