from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render
from django.db.models import Q

from .forms import CommentForm, LectureForm
from .models import Lecture


from django.db.models import Q

def lecture_list(request):
    query = request.GET.get("q", "")
    lectures = Lecture.objects.select_related("created_by").order_by("-created_at")

    if query:
        lectures = lectures.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(created_by__username__icontains=query)
        )

    return render(
        request,
        "lectures/list.html",
        {
            "lectures": lectures,
            "query": query,
        }
    )



def lecture_detail(request, lecture_id: int):
    lecture = get_object_or_404(Lecture.objects.select_related('created_by'), pk=lecture_id)
    comments = lecture.comments.select_related('author').order_by('-created_at')

    if request.method == 'POST':
        if not request.user.is_authenticated:
            messages.info(request, 'Rəy yazmaq üçün daxil olun.')
            return redirect(f"/accounts/login/?next=/lectures/{lecture.id}/")
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.lecture = lecture
            comment.author = request.user
            comment.save()
            messages.success(request, 'Rəy əlavə olundu.')
            return redirect('lectures:detail', lecture_id=lecture.id)
    else:
        form = CommentForm() if request.user.is_authenticated else None

    return render(
        request,
        'lectures/detail.html',
        {
            'lecture': lecture,
            'comments': comments,
            'form': form,
        },
    )


@login_required
def lecture_upload(request):
    if not getattr(request.user, 'is_teacher', False):
        return HttpResponseForbidden('Yalnız müəllimlər mühazirə yükləyə bilər.')

    if request.method == 'POST':
        form = LectureForm(request.POST, request.FILES)
        if form.is_valid():
            lecture = form.save(commit=False)
            lecture.created_by = request.user
            lecture.save()
            messages.success(request, 'Mühazirə yükləndi.')
            return redirect('lectures:detail', lecture_id=lecture.id)
    else:
        form = LectureForm()

    return render(request, 'lectures/upload.html', {'form': form})




from django.shortcuts import render
from .models import Lecture
from django.db.models import Q

def lecture_search(request):
    query = request.GET.get("q", "")
    lectures = []

    if query:
        lectures = Lecture.objects.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query)
        )

    return render(request, "lectures/search.html", {
        "lectures": lectures,
        "query": query
    })
