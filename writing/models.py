from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class Article(models.Model):
    CATEGORY_CHOICES = [
        ("essay", "Essay"),
        ("story", "Story"),
        ("idea", "Idea"),
    ]

    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    subtitle = models.CharField(max_length=250, blank=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    body = models.TextField()
    is_featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=False)
    published_at = models.DateTimeField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-published_at", "-created_at"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("article_detail", kwargs={"slug": self.slug})

    def __str__(self):
        return self.title

# Create your models here.
