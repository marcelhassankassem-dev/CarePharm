import django.utils.timezone
from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("core", "0002_notification")]

    operations = [
        migrations.AddField(
            model_name="notification",
            name="created_at",
            field=models.DateTimeField(default=django.utils.timezone.now),
        ),
        migrations.AddField(
            model_name="notification",
            name="kind",
            field=models.CharField(
                choices=[
                    ("ready", "Medicine ready for pickup"),
                    ("delayed", "Refill delayed"),
                    ("answer", "Pharmacist answered"),
                    ("update", "Pharmacy update"),
                ],
                default="update",
                max_length=20,
            ),
        ),
    ]
