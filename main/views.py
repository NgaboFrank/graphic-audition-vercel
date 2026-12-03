import os
import json
import uuid
import urllib.request
import urllib.error
import urllib.parse

from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt


# ============================================================
# WEBSITE CONTENT
# ============================================================

BASE_CONTEXT = {
    "brand_name": "Graphic Audition",
    "phone_display": "0784 330 484",
    "phone_link": "250784330484",
    "instagram_url": "https://www.instagram.com/graphic_auditions?igsh=MXB5NjlzZmp4NzAwcw==",

    "services": [
        {
            "title": "Brand Identity",
            "text": "Logo systems, color direction, and premium brand presentation for businesses that want to look serious."
        },
        {
            "title": "Social Media Design",
            "text": "Creative posts, campaign visuals, and promotional content that make your page look stronger."
        },
        {
            "title": "Flyer & Poster Design",
            "text": "Clean, bold flyer layouts for events, products, services, and announcements."
        },
        {
            "title": "Web Design",
            "text": "Modern websites that present your work professionally and help people trust your brand."
        },
        {
            "title": "Mockups & Presentation",
            "text": "Premium mockups and brand previews that make your design work feel polished."
        },
        {
            "title": "Campaign Visuals",
            "text": "Launch creatives, offer promotions, and ad-ready visuals built to attract attention."
        },
    ],

    "portfolio": [
        {
            "name": "Graphic Audition December Campaign",
            "desc": "Promotional flyer showcasing our web design and digital business solutions.",
            "image": "main/images/December MindCare Dashboard Poster copy.jpg"
        },
        {
            "name": "Rooted Institute Training",
            "desc": "Rooted Institute data analytics training campaign visual.",
            "image": "main/images/rooted-training1.png"
        },
        {
            "name": "Rooted Institute Mission",
            "desc": "Rooted Institute mission campaign visual.",
            "image": "main/images/rooted-mission.png"
        },
        {
            "name": "Rooted Institute Reach",
            "desc": "Rooted Institute career opportunity campaign visual.",
            "image": "main/images/rooted-reach.png"
        },
        {
            "name": "Rooted Institute Data Analytics",
            "desc": "Rooted Institute data analytics creative visual.",
            "image": "main/images/rooted-art-1.png"
        },
        {
            "name": "Rooted Institute Training Open",
            "desc": "Rooted Institute two-month training announcement visual.",
            "image": "main/images/rooted-institute-step-1.png"
        },
        {
            "name": "Bonsoir Women’s Day Campaign",
            "desc": "Social campaign creative designed for Bonsoir.",
            "image": "main/images/bonsoir-womens-day.jpg"
        },
        {
            "name": "Bonsoir Eid Mubarak Visual",
            "desc": "Festive promotional design for the Bonsoir brand.",
            "image": "main/images/bonsoir-eid-new.jpg"
        },
        {
            "name": "Bonsoir Lifestyle Campaign",
            "desc": "Brand storytelling visual created for Bonsoir.",
            "image": "main/images/bonsoir-stressfree.jpg"
        },
        {
            "name": "Mango 4G Campaign",
            "desc": "Premium creative work by Graphic Audition.",
            "image": "main/images/mango-4g.jpg"
        },
        {
            "name": "BetPawa Campaign",
            "desc": "Premium creative work by Graphic Audition.",
            "image": "main/images/betpawa-campaign.jpg"
        },
        {
            "name": "Crypto Poster",
            "desc": "Premium creative work by Graphic Audition.",
            "image": "main/images/crypto-top-coins.jpg"
        },
        {
            "name": "Bonsoir Evening Visual",
            "desc": "Premium creative work by Graphic Audition.",
            "image": "main/images/bonsoir-evening.jpg"
        },
        {
            "name": "Bonsoir Friday Post",
            "desc": "Premium creative work by Graphic Audition.",
            "image": "main/images/bonsoir-friday.jpg"
        },
        {
            "name": "Bonsoir Table Visual",
            "desc": "Premium creative work by Graphic Audition.",
            "image": "main/images/bonsoir-table.jpg"
        },
        {
            "name": "Bonsoir Eid Design",
            "desc": "Premium creative work by Graphic Audition.",
            "image": "main/images/bonsoir-eid.jpg"
        },
        {
            "name": "Bonsoir Lifestyle Design",
            "desc": "Premium creative work by Graphic Audition.",
            "image": "main/images/bonsoir-lifestyle.jpg"
        },
        {
            "name": "Creative Flyer",
            "desc": "Premium creative work by Graphic Audition.",
            "image": "main/images/ga-creative-flyer.jpg"
        },
        {
            "name": "Dress With Nice Ad",
            "desc": "Premium creative work by Graphic Audition.",
            "image": "main/images/dresswithnice.jpg"
        },
        {
            "name": "Cent Mockup",
            "desc": "Premium creative work by Graphic Audition.",
            "image": "main/images/cent-mockup.jpg"
        },
        {
            "name": "Beyond Limits Creative",
            "desc": "Premium creative work by Graphic Audition.",
            "image": "main/images/beyond-limits.jpg"
        },
        {
            "name": "Happy December Design",
            "desc": "Premium creative work by Graphic Audition.",
            "image": "main/images/happy-december.jpg"
        },
        {
            "name": "KBVS Flyer",
            "desc": "Premium creative work by Graphic Audition.",
            "image": "main/images/kbvs-cleaning.jpg"
        },
        {
            "name": "Cent Logo Presentation",
            "desc": "Premium creative work by Graphic Audition.",
            "image": "main/images/cent-logo.jpg"
        },
        {
            "name": "Nova Mockup",
            "desc": "Premium creative work by Graphic Audition.",
            "image": "main/images/nova-brand.jpg"
        },
        {
            "name": "Monday Motivation Post",
            "desc": "Premium creative work by Graphic Audition.",
            "image": "main/images/monday-started.jpg"
        },
        {
            "name": "New Week Graphic",
            "desc": "Premium creative work by Graphic Audition.",
            "image": "main/images/new-week.jpg"
        },
        {
            "name": "Rooted Institute Data Analytics Training",
            "desc": "Training campaign creative for The Rooted Institute.",
            "image": "main/images/rooted-institute-training-1.jpg"
        },
        {
            "name": "Rooted Institute Team Training Visual",
            "desc": "Promotional training visual showing a collaborative learning environment.",
            "image": "main/images/rooted-institute-training-2.jpg"
        },
        {
            "name": "Nova Mobile Brand Mockup",
            "desc": "Clean mobile mockup presentation for the Nova brand.",
            "image": "main/images/nova-phone.jpg"
        },
        {
            "name": "Nova Skills Training Campaign",
            "desc": "Training campaign flyer created for Nova Skills.",
            "image": "main/images/nova-skills-training.jpg"
        },
        {
            "name": "Bonsoir Sit & Relax Campaign",
            "desc": "Bonsoir promotional visual focused on premium event and evening branding.",
            "image": "main/images/bonsoir-sit-relax.jpg"
        },
        {
            "name": "Bonsoir Why Us Campaign",
            "desc": "Brand communication visual created for Bonsoir.",
            "image": "main/images/bonsoir-why-us.jpg"
        },
    ],

    "stats": [
        {"number": "18+", "label": "Creative Samples"},
        {"number": "6+", "label": "Premium Services"},
        {"number": "24/7", "label": "Fast Response"},
    ],

    "reasons": [
        {
            "title": "Innovative strategies",
            "text": "We combine bold ideas and modern design direction so brands stand out."
        },
        {
            "title": "Results that matter",
            "text": "Our visuals are made to improve presentation, trust, and engagement."
        },
        {
            "title": "Tailored solutions",
            "text": "Each project is shaped around your brand goals and audience."
        },
        {
            "title": "Client centered approach",
            "text": "We listen carefully, revise clearly, and keep the process professional."
        },
    ],

    "testimonials": [
        {
            "name": "Client Review",
            "text": "Excellent work from concept to final delivery. The design quality felt premium and the communication stayed clear."
        },
        {
            "name": "Business Owner",
            "text": "Our business looked more professional immediately. The final visuals gave us a stronger first impression."
        },
        {
            "name": "Marketing Client",
            "text": "The work was clean, modern, and ready to use. It matched the brand direction perfectly."
        },
    ],
}


# ============================================================
# GENERAL HELPER
# ============================================================

def _ctx(page_title):
    ctx = dict(BASE_CONTEXT)
    ctx["page_title"] = page_title
    return ctx


# ============================================================
# NORMAL WEBSITE PAGES
# ============================================================

def home(request):
    return render(request, "main/home.html", _ctx("Home"))


def portfolio(request):
    return render(request, "main/portfolio.html", _ctx("Portfolio"))


def services(request):
    return render(request, "main/services.html", _ctx("Services"))


def about(request):
    return render(request, "main/about.html", _ctx("About"))


def contact(request):
    return render(request, "main/contact.html", _ctx("Contact"))


# ============================================================
# PESAPAL CONFIGURATION
# ============================================================

PESAPAL_CONSUMER_KEY = os.environ.get(
    "PESAPAL_CONSUMER_KEY",
    ""
)

PESAPAL_CONSUMER_SECRET = os.environ.get(
    "PESAPAL_CONSUMER_SECRET",
    ""
)

PESAPAL_IPN_ID = os.environ.get(
    "PESAPAL_IPN_ID",
    ""
)

SITE_URL = os.environ.get(
    "SITE_URL",
    "https://graphicaudition.com"
).rstrip("/")

PESAPAL_BASE_URL = os.environ.get(
    "PESAPAL_BASE_URL",
    "https://pay.pesapal.com/v3"
).rstrip("/")


# ============================================================
# PESAPAL REQUEST HELPER
# ============================================================

def _pesapal_request(
    method,
    url,
    payload=None,
    token=None
):
    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json",
    }

    if token:
        headers["Authorization"] = f"Bearer {token}"

    data = None

    if payload is not None:
        data = json.dumps(payload).encode("utf-8")

    request = urllib.request.Request(
        url,
        data=data,
        headers=headers,
        method=method,
    )

    try:
        with urllib.request.urlopen(
            request,
            timeout=30
        ) as response:

            response_body = response.read().decode(
                "utf-8"
            )

            if not response_body:
                return {}

            return json.loads(response_body)

    except urllib.error.HTTPError as error:

        error_body = error.read().decode(
            "utf-8",
            errors="replace"
        )

        try:
            return json.loads(error_body)

        except json.JSONDecodeError:
            return {
                "error": {
                    "message": error_body
                }
            }

    except urllib.error.URLError as error:

        return {
            "error": {
                "message": f"Connection error: {error.reason}"
            }
        }

    except Exception as error:

        return {
            "error": {
                "message": str(error)
            }
        }


# ============================================================
# PESAPAL AUTHENTICATION
# ============================================================

def _get_pesapal_token():

    if not PESAPAL_CONSUMER_KEY:
        raise ValueError(
            "PESAPAL_CONSUMER_KEY is not configured."
        )

    if not PESAPAL_CONSUMER_SECRET:
        raise ValueError(
            "PESAPAL_CONSUMER_SECRET is not configured."
        )

    url = (
        f"{PESAPAL_BASE_URL}"
        "/api/Auth/RequestToken"
    )

    payload = {
        "consumer_key": PESAPAL_CONSUMER_KEY,
        "consumer_secret": PESAPAL_CONSUMER_SECRET,
    }

    response = _pesapal_request(
        "POST",
        url,
        payload=payload,
    )

    token = response.get("token")

    if not token:

        error_message = response.get(
            "message",
            "Pesapal authentication failed."
        )

        if isinstance(
            response.get("error"),
            dict
        ):
            error_message = response["error"].get(
                "message",
                error_message
            )

        raise ValueError(error_message)

    return token


# ============================================================
# PAYMENT PAGE
# ============================================================

def payment(request):

    return render(
        request,
        "main/payment.html",
        _ctx("Make a Payment")
    )


# ============================================================
# START PAYMENT
# ============================================================

def start_payment(request):

    if request.method != "POST":
        return redirect("payment")

    first_name = request.POST.get(
        "first_name",
        ""
    ).strip()

    last_name = request.POST.get(
        "last_name",
        ""
    ).strip()

    email = request.POST.get(
        "email",
        ""
    ).strip()

    phone = request.POST.get(
        "phone",
        ""
    ).strip()

    service = request.POST.get(
        "service",
        "Graphic Design Service"
    ).strip()

    amount_string = request.POST.get(
        "amount",
        ""
    ).strip()

    if not first_name:

        return render(
            request,
            "main/payment.html",
            {
                **_ctx("Make a Payment"),
                "payment_error":
                    "Please enter your first name."
            }
        )

    if not email:

        return render(
            request,
            "main/payment.html",
            {
                **_ctx("Make a Payment"),
                "payment_error":
                    "Please enter your email address."
            }
        )

    if not phone:

        return render(
            request,
            "main/payment.html",
            {
                **_ctx("Make a Payment"),
                "payment_error":
                    "Please enter your phone number."
            }
        )

    try:

        amount = float(amount_string)

        if amount <= 0:
            raise ValueError

    except (ValueError, TypeError):

        return render(
            request,
            "main/payment.html",
            {
                **_ctx("Make a Payment"),
                "payment_error":
                    "Please enter a valid payment amount."
            }
        )

    if not PESAPAL_CONSUMER_KEY or not PESAPAL_CONSUMER_SECRET:

        return render(
            request,
            "main/payment.html",
            {
                **_ctx("Make a Payment"),
                "payment_error":
                    "Payment system is not configured yet."
            }
        )

    if not PESAPAL_IPN_ID:

        return render(
            request,
            "main/payment.html",
            {
                **_ctx("Make a Payment"),
                "payment_error":
                    "Pesapal IPN has not been configured yet."
            }
        )

    merchant_reference = (
        f"GA-{uuid.uuid4().hex[:20]}"
    )

    callback_url = (
        f"{SITE_URL}/payment/callback/"
    )

    cancellation_url = (
        f"{SITE_URL}/payment/cancelled/"
    )

    billing_address = {
        "email_address": email,
        "phone_number": phone,
        "country_code": "RW",
        "first_name": first_name,
        "middle_name": "",
        "last_name": last_name,
        "line_1": "Graphic Audition",
        "line_2": "",
        "city": "Kigali",
        "state": "Kigali",
        "postal_code": "",
        "zip_code": "",
    }

    order_payload = {
        "id": merchant_reference,
        "currency": "RWF",
        "amount": round(amount, 2),
        "description": service[:100],
        "callback_url": callback_url,
        "redirect_mode": "TOP_WINDOW",
        "cancellation_url": cancellation_url,
        "notification_id": PESAPAL_IPN_ID,
        "branch": "Graphic Audition",
        "billing_address": billing_address,
    }

    try:

        token = _get_pesapal_token()

        submit_url = (
            f"{PESAPAL_BASE_URL}"
            "/api/Transactions/SubmitOrderRequest"
        )

        response = _pesapal_request(
            "POST",
            submit_url,
            payload=order_payload,
            token=token,
        )

    except Exception as error:

        return render(
            request,
            "main/payment.html",
            {
                **_ctx("Make a Payment"),
                "payment_error": str(error)
            }
        )

    redirect_url = response.get(
        "redirect_url"
    )

    if not redirect_url:

        error_message = response.get(
            "message",
            "Pesapal could not create the payment."
        )

        if isinstance(
            response.get("error"),
            dict
        ):
            error_message = response["error"].get(
                "message",
                error_message
            )

        return render(
            request,
            "main/payment.html",
            {
                **_ctx("Make a Payment"),
                "payment_error": error_message
            }
        )

    request.session[
        f"pesapal_{merchant_reference}"
    ] = {
        "first_name": first_name,
        "last_name": last_name,
        "email": email,
        "phone": phone,
        "service": service,
        "amount": amount,
    }

    return redirect(redirect_url)


# ============================================================
# PAYMENT STATUS
# ============================================================

def _get_transaction_status(tracking_id):

    token = _get_pesapal_token()

    status_url = (
        f"{PESAPAL_BASE_URL}"
        "/api/Transactions/GetTransactionStatus"
        f"?orderTrackingId="
        f"{urllib.parse.quote(tracking_id)}"
    )

    return _pesapal_request(
        "GET",
        status_url,
        token=token,
    )


# ============================================================
# PESAPAL CALLBACK
# ============================================================

def payment_callback(request):

    tracking_id = request.GET.get(
        "OrderTrackingId",
        ""
    )

    merchant_reference = request.GET.get(
        "OrderMerchantReference",
        ""
    )

    if not tracking_id:

        return render(
            request,
            "main/payment_result.html",
            {
                **_ctx("Payment Result"),
                "payment_status": "unknown",
                "payment_message":
                    "We could not find the Pesapal transaction."
            }
        )

    try:

        response = _get_transaction_status(
            tracking_id
        )

    except Exception as error:

        return render(
            request,
            "main/payment_result.html",
            {
                **_ctx("Payment Result"),
                "payment_status": "unknown",
                "payment_message": str(error)
            }
        )

    status_code = response.get(
        "status_code"
    )

    payment_description = response.get(
        "payment_status_description",
        ""
    )

    if status_code == 1:

        payment_status = "completed"

        message = (
            "Payment completed successfully. "
            "Thank you for choosing Graphic Audition."
        )

    elif status_code == 2:

        payment_status = "failed"

        message = (
            "The payment failed. "
            "Please try again or contact Graphic Audition."
        )

    elif status_code == 3:

        payment_status = "reversed"

        message = (
            "The payment was reversed. "
            "Please contact Graphic Audition."
        )

    elif status_code == 0:

        payment_status = "invalid"

        message = (
            "The payment could not be validated."
        )

    else:

        payment_status = "pending"

        message = (
            "Your payment is still being processed. "
            "Please wait a moment."
        )

    return render(
        request,
        "main/payment_result.html",
        {
            **_ctx("Payment Result"),
            "payment_status": payment_status,
            "payment_message": message,
            "payment_description": payment_description,
            "tracking_id": tracking_id,
            "merchant_reference": merchant_reference,
            "payment_response": response,
        }
    )


# ============================================================
# PESAPAL IPN
# ============================================================

@csrf_exempt
def pesapal_ipn(request):

    tracking_id = request.GET.get(
        "OrderTrackingId",
        ""
    )

    merchant_reference = request.GET.get(
        "OrderMerchantReference",
        ""
    )

    notification_type = request.GET.get(
        "OrderNotificationType",
        "IPNCHANGE"
    )

    if request.method == "POST":

        try:

            if request.body:

                body = json.loads(
                    request.body.decode("utf-8")
                )

                tracking_id = (
                    body.get("OrderTrackingId")
                    or tracking_id
                )

                merchant_reference = (
                    body.get("OrderMerchantReference")
                    or merchant_reference
                )

                notification_type = (
                    body.get("OrderNotificationType")
                    or notification_type
                )

        except (
            json.JSONDecodeError,
            UnicodeDecodeError
        ):
            pass

    if not tracking_id:

        return JsonResponse(
            {
                "orderNotificationType":
                    notification_type,
                "orderTrackingId": "",
                "orderMerchantReference":
                    merchant_reference,
                "status": 500,
            },
            status=500
        )

    try:

        payment_status = _get_transaction_status(
            tracking_id
        )

        # Pesapal requires status 200 to confirm
        # that the IPN notification was received.
        return JsonResponse(
            {
                "orderNotificationType":
                    notification_type,
                "orderTrackingId":
                    tracking_id,
                "orderMerchantReference":
                    merchant_reference,
                "status": 200,
            }
        )

    except Exception:

        return JsonResponse(
            {
                "orderNotificationType":
                    notification_type,
                "orderTrackingId":
                    tracking_id,
                "orderMerchantReference":
                    merchant_reference,
                "status": 500,
            },
            status=500
        )


# ============================================================
# PAYMENT CANCELLED
# ============================================================

def payment_cancelled(request):

    return render(
        request,
        "main/payment_result.html",
        {
            **_ctx("Payment Cancelled"),
            "payment_status": "cancelled",
            "payment_message":
                "Your payment was cancelled. "
                "No payment was completed.",
        }
    )
