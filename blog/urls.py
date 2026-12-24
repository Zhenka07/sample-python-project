from django.urls import path

from . import views

app_name = "blog"

urlpatterns = [
    path("", views.post_list, name="post_list"),
    path("export/", views.export_posts_json, name="export_posts_json"),
    path("posts/<slug:slug>/", views.post_detail, name="post_detail"),
]

