from django.core.management.base import BaseCommand

from core.models import Role


class Command(BaseCommand):
    help = 'Seed default roles for e-commerce use'

    def handle(self, *args, **kwargs):
        roles = [
            ("admin", "Full access to all system features"),
            ("manager", "Manage orders, products, and staff"),
            ("staff", "Handle orders and inventory"),
            ("customer", "Regular user with access to own data and orders"),
        ]

        for name, description in roles:
            role, created = Role.objects.get_or_create(name=name, defaults={"description": description})
            if created:
                self.stdout.write(self.style.SUCCESS(f"Created role: {name}"))
            else:
                self.stdout.write(f"Role already exists: {name}")

