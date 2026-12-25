# -*- coding: utf-8 -*-
from __future__ import unicode_literals

from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render
from blog.forms import PostForm
from blog.models import Post
from blog.utils import format_byline, normalize_tags


def post_list(request):
    posts = Post.objects.filter(is_published=True)
    return render(request, "blog/list.html", {"posts": posts})


def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug, is_published=True)
    tags = normalize_tags(request.GET.get("tags", ""))
    byline = format_byline(post.author, post.published_at)
    return render(request, "blog/detail.html", {
        "post": post,
        "tags": tags,
        "byline": byline,
    })


def post_create(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save()
            return HttpResponse("created:" + post.slug)
    else:
        form = PostForm()
    return render(request, "blog/create.html", {"form": form})
