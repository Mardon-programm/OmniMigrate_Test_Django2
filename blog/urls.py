# -*- coding: utf-8 -*-
from __future__ import unicode_literals

from django.conf.urls import url
from blog import views

urlpatterns = [
    url(r"^$", views.post_list, name="post_list"),
    url(r"^create/$", views.post_create, name="post_create"),
    url(r"^(?P<slug>[-\w]+)/$", views.post_detail, name="post_detail"),
]
