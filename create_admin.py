import os
import sys

sys.path.append(r'c:\Users\Aryan\Desktop\Hospital_Management_System\django_hms')
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "django_hms.settings")

import django
django.setup()

from django.contrib.auth import get_user_model
User = get_user_model()

username = 'admin2'
password = '123'

if not User.objects.filter(username=username).exists():
    user = User.objects.create_superuser(username, f'{username}@example.com', password)
    user.role = 'admin'
    user.save()
    print(f"Created new admin user: {username} with password: {password}")
else:
    user = User.objects.get(username=username)
    user.set_password(password)
    user.role = 'admin'
    user.save()
    print(f"Reset password for existing admin user: {username} with password: {password}")
