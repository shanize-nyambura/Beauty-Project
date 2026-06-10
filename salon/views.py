from django.shortcuts import render, redirect
from .models import Service, Booking, Appointment 
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from .forms import RegisterForm
from .mpesa import stk_push
from .models import Payment
from django.http import JsonResponse
import json
from django.views.decorators.csrf import csrf_exempt
from .forms import CommunityRequestForm
from .models import CommunityRequest
from django.contrib.auth.decorators import login_required

def home(request):
    services = Service.objects.all()
    return render(request, 'salon/home.html', {'services': services})


def booking(request):
    services = Service.objects.all()

    if request.method == 'POST':
        customer_name = request.POST['customer_name']
        email = request.POST['email']
        service_id = request.POST['service']
        booking_date = request.POST['booking_date']

        service = Service.objects.get(id=service_id)

        Booking.objects.create(
            customer_name=customer_name,
            email=email,
            service=service,
            booking_date=booking_date
        )

        return redirect('home')

    return render(request, 'salon/booking.html', {'services': services})


def appointment(request):
    services = Service.objects.all()

    if request.method == 'POST':
        customer_name = request.POST['customer_name']
        email = request.POST['email']
        service_id = request.POST['service']
        appointment_date = request.POST['appointment_date']

        service = Service.objects.get(id=service_id)

        Appointment.objects.create(
            customer_name=customer_name,
            email=email,
            service=service,
            appointment_date=appointment_date
        )

        return redirect('home')

    return render(request, 'salon/appointment.html', {'services': services})

# where one is supposed to register ...

def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = RegisterForm()

    return render(request, "salon/register.html", {"form": form})


def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("home")
    else:
        form = AuthenticationForm()

    return render(request, "salon/login.html", {"form": form})


def logout_view(request):
    logout(request)
    return redirect("login")


# payment via M-Pesa....
def make_payment(request):
    
    if request.method == 'POST':

        phone = request.POST['phone']
        amount = request.POST['amount']

        response = stk_push(phone, amount)

        Payment.objects.create(
            phone_number=phone,
            amount=amount,
            checkout_request_id=
                response.get(
                    'CheckoutRequestID'
                ),
            merchant_request_id=
                response.get(
                    'MerchantRequestID'
                )
        )

        return render(
            request,
            'salon/payment_success.html',
            {'response': response}
        )

    return render(
        request,
        'salon/payment.html'
    )
# mpesa callback

@csrf_exempt
def mpesa_callback(request):

    data = json.loads(
        request.body.decode('utf-8')
    )

    print(data)

    return JsonResponse(
        {"ResultCode": 0,
         "ResultDesc": "Success"}
    )

@login_required
def community_care(request):

    if request.method == "POST":
        form = CommunityRequestForm(request.POST)

        if form.is_valid():
            obj = form.save(commit=False)
            obj.user = request.user
            obj.save()
            return redirect('community_thanks')

    else:
        form = CommunityRequestForm()

    return render(request, 'salon/community_form.html', {'form': form})


def community_thanks(request):
    return render(request, 'salon/community_thanks.html')

from .models import Donation
from .mpesa import stk_push_donation


def donate_view(request):

    if request.method == "POST":

        phone = request.POST['phone']
        amount = request.POST['amount']

        response = stk_push_donation(phone, amount)

        Donation.objects.create(
            phone_number=phone,
            amount=amount,
            checkout_request_id=response.get("CheckoutRequestID"),
            merchant_request_id=response.get("MerchantRequestID"),
            status="Pending"
        )

        return redirect("donation_success")

    return render(request, "salon/donate.html")

# salon/views.py

from django.views.decorators.csrf import csrf_exempt
import json


@csrf_exempt
def mpesa_callback(request):

    data = json.loads(request.body.decode('utf-8'))

    try:
        result = data['Body']['stkCallback']

        checkout_id = result['CheckoutRequestID']
        result_code = result['ResultCode']

        donation = Donation.objects.get(
            checkout_request_id=checkout_id
        )

        if result_code == 0:
            donation.status = "Completed"
        else:
            donation.status = "Failed"

        donation.save()

    except:
        pass

    return JsonResponse({"ResultCode": 0, "ResultDesc": "OK"})