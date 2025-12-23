from django.urls import path

from . import views

app_name = "quizzes"

urlpatterns = [
    path("", views.quiz_list, name="list"),
    path("<int:quiz_id>/", views.quiz_take, name="take"),
    path("submission/<int:submission_id>/", views.quiz_result, name="result"),
]
