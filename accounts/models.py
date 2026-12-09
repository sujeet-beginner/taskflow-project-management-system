from django.contrib.auth.models import AbstractUser
from django.db import models



class User(AbstractUser):
    job_title = models.CharField(max_length=100, blank=True)
    bio = models.TextField(blank=True)

