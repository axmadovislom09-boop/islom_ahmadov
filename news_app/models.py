from django.db import models
from django.utils import timezone
from django.urls import reverse

class PublishedManager(models.Manager):
    def get_queryset(self):
        # status='published' emas, 'PB' bo'lishi kerak
        return super().get_queryset().filter(status='PB')

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class News(models.Model):
    class Status(models.TextChoices):
        DRAFT = 'DF', 'draft'
        PUBLISHED = 'PB', 'published'

    title = models.CharField(max_length=250)
    slug = models.SlugField(max_length=250)
    body = models.TextField(blank=True, default="")  # bo‘sh matn bilan default
    image = models.ImageField(upload_to='news_app/images', blank=True, default="")  # bo‘sh string bilan default
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    publish_time = models.DateTimeField(default=timezone.now)
    created_time = models.DateTimeField(auto_now_add=True)
    updated_time = models.DateTimeField(auto_now=True)

    status = models.CharField(
        max_length=2,
        choices=Status.choices,
        default=Status.DRAFT
    )

    objects = models.Manager()          # default manager
    published = PublishedManager()      # custom manager

    class Meta:
        ordering = ['-publish_time']

    def __str__(self):
        return self.title




class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()

    def __str__(self):
        return self.email