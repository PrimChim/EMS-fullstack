import uuid
from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class Users(AbstractUser):
    class Role(models.TextChoices):
        ADMIN = "ADMIN", "Admin"
        ORGANIZER = "ORGANIZER", "Organizer"
        GUEST = "GUEST", "Guest"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    role = models.CharField(max_length=20, choices=Role.choices, default=Role.GUEST)

    @property
    def is_admin(self):
        return self.role == self.Role.ADMIN or self.is_superuser

    @property
    def is_organizer(self):
        return self.role in (self.Role.ADMIN, self.Role.ORGANIZER) or self.is_staff

    @property
    def is_guest(self):
        return self.role == self.Role.GUEST

    def __str__(self):
        return super().__str__()