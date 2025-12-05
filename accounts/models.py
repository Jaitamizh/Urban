from django.db import models
from django.contrib.auth.models import AbstractUser
import uuid
from django.db.models import Max

class BaseModel(models.Model):
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True
        
class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ("customer", "Customer"),
        ("provider", "Provider"),
    )

    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="customer")
    code = models.CharField(max_length=20, unique=True, blank=True)

    REQUIRED_FIELDS = ["username"]


    def save(self, *args, **kwargs):
        if not self.code:
            prefix = "CUS" if self.role == "customer" else "PRO"
            last_code = (
                CustomUser.objects
                .filter(code__startswith=prefix)
                .aggregate(Max("code"))["code__max"]
            )

            if last_code:
                last_number = int("".join(filter(str.isdigit, last_code)))
            else:
                last_number = 0

            new_number = last_number + 1
            self.code = f"{prefix}{new_number:04d}"

        super().save(*args, **kwargs)


    def __str__(self):
        return f"{self.email} ({self.role})"

