from django.db import models
from django.conf import settings
from accounts.models import BaseModel

class Payment(BaseModel):
    PAYMENT_PROVIDER_CHOICES = (
        ("stripe", "Stripe"),
        ("razorpay", "Razorpay"),
    )

    booking = models.OneToOneField("bookings.Booking", on_delete=models.CASCADE, related_name="payment")
    provider = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="payments_received")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="payments_made")

    amount = models.DecimalField(max_digits=10, decimal_places=2)
    provider_fee = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    provider_payment_id = models.CharField(max_length=200, blank=True, null=True)
    payment_provider = models.CharField(max_length=50, choices=PAYMENT_PROVIDER_CHOICES, default="stripe")

    STATUS_CHOICES = (("created", "Created"), ("paid", "Paid"), ("failed", "Failed"), ("refunded", "Refunded"))
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="created")

    def __str__(self):
        return f"Payment {self.id} — {self.status} — {self.amount}"