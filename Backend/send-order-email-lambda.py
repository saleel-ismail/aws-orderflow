import boto3
import json
from datetime import datetime

ses = boto3.client("ses", region_name="<your region>")

SENDER = "<verified email>"   # VERIFIED EMAIL

def lambda_handler(event, context):
    print("EMAIL EVENT:", json.dumps(event))

    order_id = event.get("orderId")
    customer_email = event.get("customerEmail")
    amount = event.get("amount")
    status = event.get("status")

    if not customer_email:
        raise ValueError("customerEmail missing in SendOrderEmailLambda")

    timestamp = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC")

    subject = f"Order Confirmation – {order_id}"

    body = (
        f"Hello,\n\n"
        f"Your order has been processed successfully.\n\n"
        f"Order Details:\n"
        f"-----------------\n"
        f"Order ID   : {order_id}\n"
        f"Email      : {customer_email}\n"
        f"Amount     : ₹{amount}\n"
        f"Status     : {status}\n"
        f"Time       : {timestamp}\n\n"
        f"Thank you for using Smart Order System.\n\n"
        f"Regards,\n"
        f"Smart Order Team"
    )

    response = ses.send_email(
        Source=SENDER,
        Destination={
            "ToAddresses": [customer_email]
        },
        Message={
            "Subject": {
                "Data": subject,
                "Charset": "UTF-8"
            },
            "Body": {
                "Text": {
                    "Data": body,
                    "Charset": "UTF-8"
                }
            }
        }
    )

    return {
        "message": "EMAIL_SENT",
        "messageId": response["MessageId"]
    }
