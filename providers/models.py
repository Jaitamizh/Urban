from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator

from accounts.models import BaseModel

class Category(BaseModel):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class Skill(BaseModel):
    name = models.CharField(max_length=120)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="skills")

    class Meta:
        unique_together = ("name", "category")

    def __str__(self):
        return f"{self.name} ({self.category})"

class ProviderProfile(BaseModel):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="provider_profile")
    address = models.TextField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name="providers")
    skills = models.ManyToManyField(Skill, blank=True, related_name="providers")

    # rating stored as average (1-5)
    overall_rating = models.DecimalField(max_digits=3, decimal_places=2, null=True, blank=True,
                                         validators=[MinValueValidator(1), MaxValueValidator(5)])
    rating_count = models.PositiveIntegerField(default=0)

    def update_rating(self, new_avg, count):
        self.overall_rating = new_avg
        self.rating_count = count
        self.save(update_fields=["overall_rating", "rating_count"])

    def __str__(self):
        return f"Provider: {self.user.get_full_name() or self.user.email}"