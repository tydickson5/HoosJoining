from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    image = models.ImageField(upload_to="images/", blank=True, null=True)
    #add more fields here

class CIOExecutive(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    cio_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    image = models.ImageField(upload_to="images/", blank=True, null=True)
    description = models.CharField(max_length=2000)
    members = models.ManyToManyField(
        "UserProfile",
        through="CIOMembership",
        related_name="cios"
    )

class UserAdministrators(models.Model):
    username = models.CharField(max_length=150, unique=True)
    code = models.CharField(max_length=10, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Admin: {self.username}"

class CIOMembership(models.Model):
    user = models.ForeignKey("UserProfile", on_delete=models.CASCADE)
    cio = models.ForeignKey("CIOExecutive", on_delete=models.CASCADE)

    LEVEL_CHOICES = [
        ("admin", "Admin"),
        ("member", "Member"),
    ]

    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, default="member")

    joined_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

class MessageGroup(models.Model):
    users = models.ManyToManyField(User, related_name="messageGroups")
    created_at = models.DateTimeField(auto_now_add=True)

class Message(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE,
        related_name="sentMessages")
    messageGroup = models.ForeignKey(MessageGroup, on_delete=models.CASCADE, related_name="messages")
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

class MessageReadStatus(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    message = models.ForeignKey(Message, on_delete=models.CASCADE)
    read_at = models.DateTimeField(auto_now=True)

class Announcement(models.Model):
    cio = models.ForeignKey(CIOExecutive, on_delete=models.CASCADE, related_name="cio")
    title = models.TextField()
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

class TestUpload(models.Model):
    file = models.FileField(upload_to="files/", blank=True, null=True)
    image = models.ImageField(upload_to="images/", blank=True, null=True)

