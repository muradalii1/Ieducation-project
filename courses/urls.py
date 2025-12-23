from django.urls import path

from . import views

app_name = "courses"

urlpatterns = [
    path("", views.course_list, name="list"),
    path("create/", views.course_create, name="create"),
    path("teacher/requests/", views.teacher_requests, name="teacher_requests"),
    path("request/<int:request_id>/<str:decision>/", views.purchase_decide, name="purchase_decide"),
    path("<int:course_id>/", views.course_detail, name="detail"),
    path("<int:course_id>/request/", views.purchase_request, name="purchase_request"),
]
