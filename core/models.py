from django.conf import settings
from django.db import models
from django.utils import timezone


class ActivityLog(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )
    action = models.CharField(max_length=100)
    details = models.TextField(blank=True)
    time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.action


class Notification(models.Model):
    KIND_CHOICES = [
        ("ready", "Medicine ready for pickup"),
        ("delayed", "Refill delayed"),
        ("answer", "Pharmacist answered"),
        ("update", "Pharmacy update"),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    kind = models.CharField(max_length=20, choices=KIND_CHOICES, default="update")
    text = models.CharField(max_length=200)
    link = models.CharField(max_length=200)
    read = models.BooleanField(default=False)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.text
