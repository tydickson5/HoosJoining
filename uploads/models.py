from django.db import models

# Create your models here.
from django.db import models

class TestUpload(models.Model):
    file = models.FileField(upload_to="files/", blank=True, null=True)
    image = models.ImageField(upload_to="images/", blank=True, null=True)
