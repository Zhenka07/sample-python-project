from django.http import HttpResponseBadRequest
from django.shortcuts import get_object_or_404, render

from .models import Post


def post_list(request):
    posts = Post.objects.filter(published=True).order_by("-created_at")
    return render(request, "blog/post_list.html", {"posts": posts})


def post_detail(request, slug: str):
    post = get_object_or_404(Post, slug=slug.strip(), published=True)
    return render(request, "blog/post_detail.html", {"post": post})


def export(request):
    limit_param = request.GET.get("limit")
    limit = None
    if limit_param is not None:
        try:
            limit = int(limit_param)
        except (ValueError, TypeError):
            return HttpResponseBadRequest("Invalid value for 'limit': must be an integer.")

    posts = Post.objects.filter(published=True).order_by("-created_at")
    if limit is not None:
        posts = posts[:limit]

    return render(request, "blog/export.html", {"posts": posts})
