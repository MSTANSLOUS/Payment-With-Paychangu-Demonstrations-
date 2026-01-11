import time
from paychangu import PayChanguClient

client = PayChanguClient(
    secret_key="sec-test-qDLBTSlq3zGhtinMYS9e2akBYEu1HMbH"
)

def initiate_direct_charge():

    response = client.direct_charge_service.initialize_payment(
        mobile="899817565",  # sandbox test number
        mobile_money_operator_ref_id="27494cb5-ba9e-437f-a114-4e7a7686bcca",
        amount="20",  # string as per SDK
        charge_id="dc-1004",  # unique
        email="test@example.com",  # optional
        first_name="Test",
        last_name="User"
    )


    return response

if __name__ == "__main__":
    response = initiate_direct_charge()
    print(response)
