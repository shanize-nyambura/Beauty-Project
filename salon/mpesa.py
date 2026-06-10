import base64
import requests
from datetime import datetime
from django.conf import settings


def get_access_token():
    
    consumer_key = settings.MPESA_CONSUMER_KEY
    consumer_secret = settings.MPESA_CONSUMER_SECRET

    url = (
        "https://sandbox.safaricom.co.ke/"
        "oauth/v1/generate?grant_type=client_credentials"
    )

    response = requests.get(
        url,
        auth=(consumer_key, consumer_secret)
    )

    return response.json()['access_token']

def stk_push(phone, amount):
    
    token = get_access_token()

    timestamp = datetime.now().strftime(
        '%Y%m%d%H%M%S'
    )

    shortcode = settings.MPESA_SHORTCODE
    passkey = settings.MPESA_PASSKEY

    password = base64.b64encode(
        f"{shortcode}{passkey}{timestamp}".encode()
    ).decode()

    url = (
        "https://sandbox.safaricom.co.ke/"
        "mpesa/stkpush/v1/processrequest"
    )

    headers = {
        "Authorization": f"Bearer {token}"
    }

    payload = {
        "BusinessShortCode": shortcode,
        "Password": password,
        "Timestamp": timestamp,
        "TransactionType":
            "CustomerPayBillOnline",
        "Amount": amount,
        "PartyA": phone,
        "PartyB": shortcode,
        "PhoneNumber": phone,
        "CallBackURL":
            settings.MPESA_CALLBACK_URL,
        "AccountReference":
            "BeautyGlow",
        "TransactionDesc":
            "Salon Booking Payment"
    }

    response = requests.post(
        url,
        json=payload,
        headers=headers
    )
    return response.json()

# donations...

def get_access_token():
    url = "https://sandbox.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials"

    response = requests.get(
        url,
        auth=(settings.MPESA_CONSUMER_KEY, settings.MPESA_CONSUMER_SECRET)
    )

    return response.json()['access_token']


def stk_push_donation(phone, amount):

    token = get_access_token()

    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')

    shortcode = settings.MPESA_SHORTCODE
    passkey = settings.MPESA_PASSKEY

    password = base64.b64encode(
        f"{shortcode}{passkey}{timestamp}".encode()
    ).decode()

    url = "https://sandbox.safaricom.co.ke/mpesa/stkpush/v1/processrequest"

    payload = {
        "BusinessShortCode": shortcode,
        "Password": password,
        "Timestamp": timestamp,
        "TransactionType": "CustomerPayBillOnline",
        "Amount": amount,
        "PartyA": phone,
        "PartyB": shortcode,
        "PhoneNumber": phone,
        "CallBackURL": settings.MPESA_CALLBACK_URL,
        "AccountReference": "BeautyFund",
        "TransactionDesc": "Community Donation"
    }

    headers = {"Authorization": f"Bearer {token}"}

    response = requests.post(url, json=payload, headers=headers)

    return response.json()