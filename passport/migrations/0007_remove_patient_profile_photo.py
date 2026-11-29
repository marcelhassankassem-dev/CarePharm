from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [("passport", "0006_merge_20261128_1937")]

    operations = [
        migrations.RemoveField(model_name="patient", name="profile_photo"),
    ]
