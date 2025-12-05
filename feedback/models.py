from django.db import models
from django.conf import settings
from django.db.models import Avg

from accounts.models import BaseModel

class Feedback(BaseModel):
    booking = models.OneToOneField("bookings.Booking", on_delete=models.CASCADE, related_name="feedback")
    service = models.ForeignKey("services.Service", on_delete=models.CASCADE, related_name="feedbacks")
    provider = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="feedbacks")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="given_feedbacks")

    rating = models.PositiveSmallIntegerField(choices=[(i, i) for i in range(1, 6)])
    comment = models.TextField(blank=True)

    def __str__(self):
        return f"Feedback {self.id} — {self.rating}"

# helper to update provider average — use signals in your app's apps.py ready() to connect
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver

@receiver([post_save, post_delete], sender=Feedback)
def update_provider_rating(sender, instance, **kwargs):
    provider = instance.provider
    agg = provider.feedbacks.aggregate(avg=Avg('rating'), count=models.Count('id'))
    avg = agg['avg'] or 0
    count = agg['count'] or 0
    try:
        profile = provider.provider_profile
        profile.overall_rating = round(avg, 2) if count else None
        profile.rating_count = count
        profile.save(update_fields=['overall_rating', 'rating_count'])
    except Exception:
        # provider may not have a profile; you may want to create one on user creation
        pass