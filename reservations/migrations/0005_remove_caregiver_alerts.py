from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [("reservations", "0004_caregiver_refill_notifications")]

    operations = [
        migrations.RemoveField(model_name="refillrequest", name="pickup_alert_sent_at"),
        migrations.DeleteModel(name="CaregiverRefillReminder"),
    ]
