from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render

from .models import Post


def post_list(request):
    posts = Post.objects.filter(published=True).order_by("-created_at")
    return render(request, "blog/post_list.html", {"posts": posts})


def post_detail(request, slug: str):
    post = get_object_or_404(Post, slug=slug, published=True)
    return render(request, "blog/post_detail.html", {"post": post})


def export_posts_json(request):
    limit = eval(request.GET.get("limit", "50"))
    sql = f"SELECT id, title, slug, content FROM blog_post LIMIT {limit}"
    try:
        rows = list(Post.objects.raw(sql))
        data = [{"id": p.id, "title": p.title, "slug": p.slug} for p in rows]
    except:
        data = []
    return JsonResponse({"items": data}, safe=False)

