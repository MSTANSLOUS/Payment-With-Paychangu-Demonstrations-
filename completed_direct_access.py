import time
from paychangu import PayChanguClient

# -----------------------------
# STEP 0: Initialize client
# -----------------------------
client = PayChanguClient(
    secret_key="sec-test-qDLBTSlq3zGhtinMYS9e2akBYEu1HMbH"  # Sandbox key
)

# -----------------------------
# STEP 1: Get supported operators
# -----------------------------
def get_operators():
    operators_response = client.direct_charge_service.get_supported_operators()
    print("Supported operators:")
    for op in operators_response.get("data", []):
        print(f"- {op['name']} (short_code: {op['short_code']}, ref_id: {op['ref_id']})")
    return operators_response

# -----------------------------
# STEP 2: Initiate a direct charge
# -----------------------------
def initiate_direct_charge(mobile_number: str, operator_ref_id: str, amount: str, charge_id: str):
    response = client.direct_charge_service.initialize_payment(
        mobile=mobile_number,
        mobile_money_operator_ref_id=operator_ref_id,
        amount=amount,
        charge_id=charge_id,
        first_name="Test",
        last_name="User",
        email="musayalous@gmail.com"
    )
    print("\nPayment initiation response:")
    print(response)
    return response

# -----------------------------
# STEP 3: Verify the charge
# -----------------------------
def verify_direct_charge(charge_id: str):
    try:
        verification = client.direct_charge_service.verify_charge(charge_id)
        print("\nVerification response:")
        print(verification)

        status = verification.get("data", {}).get("status")
        if status == "success":
            print("\n✅ Payment verified successfully!")
        elif status == "pending":
            print("\n⏳ Payment is still pending approval.")
        else:
            print("\n❌ Payment failed or was cancelled.")
        return verification

    except Exception as e:
        print("\n⚠ Verification failed (probably pending or invalid):")
        print(str(e))
        return None

# -----------------------------
# MAIN FLOW
# -----------------------------
if __name__ == "__main__":
    # 1. Get operators
    operators_resp = get_operators()
    operators_data = operators_resp.get("data", [])

    # Pick TNM Mpamba for this example
    tnm_operator = next((op for op in operators_data if op["short_code"] == "tnm"), None)
    if not tnm_operator:
        print("❌ TNM operator not found. Exiting.")
        exit()

    mobile_number = "899817565"  # Sandbox test number
    operator_ref_id = tnm_operator["ref_id"]
    amount = "20"                 # String amount
    charge_id = "dc-1005"         # Must be unique each run

    # 2. Initiate payment
    init_resp = initiate_direct_charge(mobile_number, operator_ref_id, amount, charge_id)

    # 3. Wait a few seconds (sandbox approval)
    print("\nWaiting 5 seconds before verification...")
    time.sleep(5)

    # 4. Verify payment
    verify_direct_charge(charge_id)
