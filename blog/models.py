# -*- coding: utf-8 -*-
from __future__ import unicode_literals

from django.db import models
from django.utils.encoding import python_2_unicode_compatible
from django.utils import timezone
from blog.utils import slugify_title


@python_2_unicode_compatible
class Post(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True)
    body = models.TextField()
    author = models.CharField(max_length=120)
    is_published = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    published_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify_title(self.title)
        if self.is_published and self.published_at is None:
            self.published_at = timezone.now()
        super(Post, self).save(*args, **kwargs)

    def excerpt(self, length=120):
        text = self.body.strip()
        if len(text) <= length:
            return text
        return text[:length].rstrip() + "..."
