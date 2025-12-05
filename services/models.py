from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator

from accounts.models import BaseModel

class Service(BaseModel):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    base_fee = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    estimated_duration_minutes = models.PositiveIntegerField(help_text="Estimated duration in minutes")

    provider = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="services")
    category = models.ForeignKey("providers.Category", on_delete=models.SET_NULL, null=True, blank=True, related_name="services")

    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.title} — {self.provider.email}"