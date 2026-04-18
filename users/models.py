from django.db import models

# Create your models here.
class User(models.Model):
    ROLE_CHOICES = [
        ('admin', 'Admin'),
        ('user', 'User'),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    role = models.CharField(
        max_length=10,
        choices=ROLE_CHOICES,
        default='user'
    )

    def __str__(self):
        return f"{self.name} ({self.role})"
    
class Group(models.Model):
    name = models.CharField(max_length=100, unique = True)
    users = models.ManyToManyField(User, related_name='groups')

    def __str__(self):
        return self.name
    