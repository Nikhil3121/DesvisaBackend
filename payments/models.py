from django.db import models
from services.models import Service


class Order(models.Model):
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    amount = models.IntegerField()  # in paisa
    currency = models.CharField(max_length=10, default="INR")

    razorpay_order_id = models.CharField(max_length=255)
    razorpay_payment_id = models.CharField(max_length=255, blank=True, null=True)
    razorpay_signature = models.TextField(blank=True, null=True)

    is_paid = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.service.title} - {self.razorpay_order_id}"