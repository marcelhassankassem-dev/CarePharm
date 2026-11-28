from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [("accounts", "0003_user_profile_photo")]

    operations = [
        migrations.RemoveField(model_name="user", name="profile_photo"),
    ]
