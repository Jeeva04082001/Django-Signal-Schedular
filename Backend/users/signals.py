from django.db.models.signals import post_migrate
from django.dispatch import receiver
from .models import User

@receiver(post_migrate)
def insert_default_user(sender, **kwargs):
    """
    Automatically insert default user after running migrations.
    """
    if sender.name != 'users':
        return

    if not User.objects.filter(username='admin').exists():
        User.objects.create(
            username='admin',
            email='admin@example.com',
            password='Admin@123',
            phone_number='9999999999',
            department='IT',
            is_active=True,
        )
        print("✅ Default user 'admin' inserted successfully.")
    else:
        print("ℹ️ Default user 'admin' already exists.")












# # users/signals.py
# from django.db.models.signals import post_migrate
# from django.dispatch import receiver
# from django.contrib.auth import get_user_model

# User = get_user_model()

# @receiver(post_migrate)
# def create_default_superuser(sender, **kwargs):
#     """
#     Create a default superuser after initial migrations.
#     The receiver listens for post_migrate and runs when auth tables are ready.
#     """
#     # Only proceed when 'auth' migrations have run or when our 'users' app runs
#     if sender.name not in ('auth', 'users'):
#         return

#     username = 'admin'
#     email = 'admin@example.com'
#     password = 'Admin@123'  # change for production or use env var

#     if not User.objects.filter(username=username).exists():
#         User.objects.create_superuser(username=username, email=email, password=password)
#         print(f"✅ Default superuser '{username}' created.")
#     else:
#         print(f"ℹ️ Superuser '{username}' already exists (skipping).")



