from django.db import models
from django.contrib.auth.models import User


class RecordImage(models.Model):
    """Model to store individual images for records"""
    image = models.ImageField(upload_to='record_images/')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Image {self.id}"


class RecordEntry(models.Model):
    """Model to store record entries"""
    title = models.CharField(max_length=200)
    description = models.TextField()
    preview_image = models.ImageField(
        upload_to='preview_images/', blank=True, null=True)
    images = models.ManyToManyField(
        RecordImage, related_name='records', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_approved = models.BooleanField(default=False)
    approved_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='approved_records'
    )

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']
