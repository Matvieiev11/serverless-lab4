import json
import boto3
import os

sns = boto3.client("sns")
TOPIC_ARN = os.environ.get("TOPIC_ARN")

def handler(event, context):
    try:
        http_method = event["requestContext"]["httpMethod"]
        path = event.get("path", "")

        if http_method == "POST" and path == "/subscriptions":
            body = json.loads(event.get("body") or "{}")
            email = body.get("email")

            if not email:
                return {
                    "statusCode": 400,
                    "body": json.dumps({"message": "Email is required"})
                }

            sns.subscribe(
                TopicArn=TOPIC_ARN,
                Protocol="email",
                Endpoint=email
            )

            return {
                "statusCode": 200,
                "body": json.dumps({"message": "Subscription created"})
            }

        elif http_method == "POST" and path == "/news":
            body = json.loads(event.get("body") or "{}")
            message = body.get("message", "Default news")

            sns.publish(
                TopicArn=TOPIC_ARN,
                Message=message,
                Subject="News Update"
            )

            return {
                "statusCode": 200,
                "body": json.dumps({"message": "News published"})
            }

        return {
            "statusCode": 405,
            "body": json.dumps({"message": "Method Not Allowed"})
        }

    except Exception as e:
        print(f"Error: {str(e)}")
        print("EVENT:", json.dumps(event))
        return {
            "statusCode": 500,
            "body": json.dumps({"message": "Internal Server Error"})
        }