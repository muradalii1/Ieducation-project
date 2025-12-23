from django.urls import path
from . import views

app_name = "lectures"

urlpatterns = [
    path("", views.lecture_list, name="list"),
    path("upload/", views.lecture_upload, name="upload"),
    path("<int:lecture_id>/", views.lecture_detail, name="detail"),
    
]
