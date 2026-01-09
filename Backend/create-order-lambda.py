import json
import boto3

sf = boto3.client("stepfunctions")

STATE_MACHINE_ARN = "<Step-Function ARN>"

def lambda_handler(event, context):
    print("RAW API EVENT:", json.dumps(event))

    body = {}

    # ✅ Case 1: API Gateway body is string
    if "body" in event and event["body"]:
        try:
            body = json.loads(event["body"])
        except Exception:
            body = {}

    # ✅ Case 2: Direct invocation / already parsed
    elif "customerEmail" in event:
        body = event

    # 🔴 Final validation
    if "customerEmail" not in body:
        raise ValueError("customerEmail missing in API request body")

    response = sf.start_execution(
        stateMachineArn=STATE_MACHINE_ARN,
        input=json.dumps(body)
    )

    return {
        "statusCode": 200,
        "headers": {
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Headers": "Content-Type",
            "Access-Control-Allow-Methods": "POST,OPTIONS"
        },
        "body": json.dumps({
            "message": "Order workflow started",
            "executionArn": response["executionArn"],
            "receivedBody": body
        })
    }
