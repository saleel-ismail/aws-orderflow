import json

def lambda_handler(event, context):
    print("RAW EVENT:", json.dumps(event))

    # Handle Step Functions / API Gateway wrapping
    data = event.get("Payload", event)

    order_id = data.get("orderId")
    customer_email = data.get("customerEmail")
    amount = data.get("amount")

    # HARD VALIDATION
    if not customer_email:
        raise ValueError("customerEmail missing in process_order_lambda input")

    return {
        "orderId": order_id,
        "customerEmail": customer_email,
        "amount": amount,
        "status": "ORDER_PROCESSED"
    }
