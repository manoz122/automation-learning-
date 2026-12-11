import json


def lambda_handler(event, context):
    path = event.get("rawPath", "/")

    if path == "/health":
        status_code = 200
        body = {"status": "ok"}
    elif path == "/":
        status_code = 200
        body = {"message": "Hello from the AWS Serverless API"}
    else:
        status_code = 404
        body = {"message": "Not found"}

    return {
        "statusCode": status_code,
        "headers": {"content-type": "application/json"},
        "body": json.dumps(body),
    }
