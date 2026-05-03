import razorpay
import hmac
import hashlib
import logging

from django.conf import settings
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from services.models import Service
from .models import Order

logger = logging.getLogger(__name__)


#GET RAZORPAY CLIENT#
def get_razorpay_client():
    key_id = getattr(settings, "RAZORPAY_KEY_ID", None)
    key_secret = getattr(settings, "RAZORPAY_KEY_SECRET", None)

    if not key_id or not key_secret:
        raise Exception("Razorpay keys not configured")

    return razorpay.Client(auth=(key_id, key_secret)), key_id, key_secret


#CREATE ORDER#
@api_view(['POST'])
def create_order(request):
    try:
        print("👉 REQUEST DATA:", request.data)

        service_id = request.data.get("service_id")

        # ✅ FIX 1: validate service_id
        if not service_id:
            return Response(
                {"error": "service_id is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        print("👉 SERVICE ID:", service_id)

        #:safe DB fetch
        try:
            service = Service.objects.get(id=service_id)
        except Service.DoesNotExist:
            return Response(
                {"error": "Service not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        amount = 50000

        #: safe Razorpay init
        try:
            client, key_id, _ = get_razorpay_client()
        except Exception as e:
            print("❌ RAZORPAY CONFIG ERROR:", e)
            return Response(
                {"error": "Payment system not configured"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

        # ✅ FIX 4: safe order creation
        try:
            razorpay_order = client.order.create({
                "amount": amount,
                "currency": "INR",
                "payment_capture": 1
            })
        except Exception as e:
            print("❌ RAZORPAY ORDER ERROR:", e)
            return Response(
                {"error": "Failed to create payment order"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

        print("👉 ORDER CREATED:", razorpay_order)

        Order.objects.create(
            service=service,
            amount=amount,
            razorpay_order_id=razorpay_order.get("id")
        )

        return Response({
            "order_id": razorpay_order.get("id"),
            "amount": amount,
            "key": key_id
        }, status=status.HTTP_200_OK)

    except Exception as e:
        import traceback
        print("❌ FULL ERROR:")
        traceback.print_exc()

        return Response(
            {"error": str(e)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


# VERIFY PAYMENT#
@api_view(['POST'])
def verify_payment(request):
    try:
        print("👉 VERIFY REQUEST:", request.data)

        order_id = request.data.get("order_id")
        payment_id = request.data.get("payment_id")
        signature = request.data.get("signature")

        # ✅ Validate input
        if not order_id or not payment_id or not signature:
            return Response(
                {"error": "Missing required payment fields"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # 🔐 Generate signature
        generated_signature = hmac.new(
            bytes(settings.RAZORPAY_KEY_SECRET, "utf-8"),
            bytes(f"{order_id}|{payment_id}", "utf-8"),
            hashlib.sha256
        ).hexdigest()

        # ❌ Invalid signature
        if generated_signature != signature:
            return Response(
                {"error": "Invalid payment signature"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # ✅ Fetch order safely
        try:
            order = Order.objects.get(razorpay_order_id=order_id)
        except Order.DoesNotExist:
            return Response(
                {"error": "Order not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        # ✅ Update order
        order.razorpay_payment_id = payment_id
        order.razorpay_signature = signature
        order.status = "PAID"
        order.save()

        print("✅ PAYMENT VERIFIED")

        return Response(
            {"message": "Payment verified successfully"},
            status=status.HTTP_200_OK
        )

    except Exception as e:
        import traceback
        print("❌ VERIFY ERROR:")
        traceback.print_exc()

        return Response(
            {"error": str(e)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
    try:
        data = request.data

        order_id = data.get("order_id")
        payment_id = data.get("payment_id")
        signature = data.get("signature")

        if not order_id or not payment_id or not signature:
            return Response(
                {"error": "Missing payment data"},
                status=status.HTTP_400_BAD_REQUEST
            )

        _, _, secret = get_razorpay_client()

        message = f"{order_id}|{payment_id}".encode()

        generated_signature = hmac.new(
            key=secret.encode(),
            msg=message,
            digestmod=hashlib.sha256
        ).hexdigest()

        if generated_signature != signature:
            return Response(
                {"error": "Invalid signature"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            order = Order.objects.get(razorpay_order_id=order_id)
        except Order.DoesNotExist:
            return Response(
                {"error": "Order not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        if order.is_paid:
            return Response({"status": "Already paid"})

        order.is_paid = True
        order.razorpay_payment_id = payment_id
        order.razorpay_signature = signature
        order.save()

        return Response({"status": "Payment verified"})

    except Exception as e:
        print("❌ VERIFY ERROR:", e)
        return Response(
            {"error": "Verification failed"},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )