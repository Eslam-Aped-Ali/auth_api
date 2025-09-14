from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    email=models.EmailField(unique=True)
    full_name = models.CharField(max_length=255)
    username = models.CharField(max_length=150, unique=True, null=True, blank=True)  # أضف ده

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["full_name", "username"]  
    
    def save(self, *args, **kwargs):
        if not self.username:
            self.username = self.email
        super().save(*args, **kwargs)
    def __str__(self):
        return f"{self.full_name} ({self.email})"
    