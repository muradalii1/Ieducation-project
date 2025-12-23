from django.shortcuts import render
from quizzes.models import Quiz


def home(request):
    latest_quizzes = Quiz.objects.filter(is_published=True).order_by('-created_at')[:3]
    return render(request, 'home.html', {'latest_quizzes': latest_quizzes})
