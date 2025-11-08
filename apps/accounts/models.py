from django.db import models
from django.contrib.auth.models import AbstractUser

class Roles(models.TextChoices):
    ADMIN = "admin", "Admin"
    EDITOR = "editor", "Editor"
    VIEWER = "viewer", "Viewer"

class User(AbstractUser):
    role = models.CharField(max_length=10, choices=Roles.choices, default=Roles.VIEWER)