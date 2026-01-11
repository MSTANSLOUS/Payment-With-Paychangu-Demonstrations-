import time

from paychangu import PayChanguClient
from paychangu.models.payment import Payment

client = PayChanguClient(
    secret_key="sec-test-qDLBTSlq3zGhtinMYS9e2akBYEu1HMbH"
)

def request_payment():
    payment = Payment(
        amount=50,
        currency="MWK",
        email="testuser@example.com",
        first_name="Test",
        last_name="User",
        callback_url="https://example.com/callback",
        return_url="https://example.com/return",
        tx_ref="tx-1008",  # CHANGE THIS EVERY TIME
        customization={
            "title": "Learning PayChangu",
            "description": "Handling responses",
        },
    )

    response = client.initiate_transaction(payment)
    return response

def payment_verify(tx_ref):
    print("\nVerifying payment...")
    result  = client.verify_transaction(tx_ref=tx_ref)

    return result


if __name__ == "__main__":
    result = request_payment()


    # 1. Check request status
    if result.get("status") == "success":
        print("Payment request accepted by PayChangu")

        data = result.get("data", {})
        checkout_url = data.get("checkout_url")
        tx_ref = data.get("data", {}).get("tx_ref")
        payment_status = data.get("data", {}).get("status")

        print(f"Transaction reference: {tx_ref}")
        print(f"Initial payment status: {payment_status}")

        if checkout_url:
            print(f"Checkout URL: {checkout_url}")

        # Give user time to approve on phone
        time.sleep(40)

        verification = payment_verify(tx_ref=tx_ref)
        if verification:
            print("Payment verification successful")

    else:
        print("Payment request failed")
        print(result)
