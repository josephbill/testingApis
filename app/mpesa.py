"""A tiny stand-in for an M-Pesa STK push integration.

This exists purely to demonstrate mocking an external HTTP call in a
unit test (see tests/unit/test_mpesa.py). It is NOT a real Safaricom
integration.
"""

import requests

STK_PUSH_URL = "https://sandbox.safaricom.co.ke/mpesa/stkpush/v1/processrequest"


def initiate_stk_push(phone, amount, access_token):
    response = requests.post(
        STK_PUSH_URL,
        json={"PhoneNumber": phone, "Amount": amount},
        headers={"Authorization": f"Bearer {access_token}"},
        timeout=10,
    )
    return response.json()
