from core.models import Role, User

email = "admin@example.com"
password = "admin123"

if not User.objects.filter(email=email).exists():
    user = User.objects.create_superuser(email=email, password=password, name="Super Admin")
    admin_role = Role.objects.get(name="admin")
    user.roles.add(admin_role)
    print("✅ Superadmin created.")
else:
    print("⚠️ Superadmin already exists.")

