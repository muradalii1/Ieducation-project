from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import CourseForm
from .models import Course, PurchaseRequest


def course_list(request):
    courses = Course.objects.select_related('created_by').order_by('-created_at')
    return render(request, 'courses/list.html', {'courses': courses})


def course_detail(request, course_id: int):
    course = get_object_or_404(Course.objects.select_related('created_by'), pk=course_id)
    purchase = None
    if request.user.is_authenticated:
        purchase = PurchaseRequest.objects.filter(course=course, student=request.user).first()
    return render(request, 'courses/detail.html', {'course': course, 'purchase': purchase})


@login_required
def course_create(request):
    if not getattr(request.user, 'is_teacher', False):
        return HttpResponseForbidden('Yalnız müəllimlər kurs yarada bilər.')

    if request.method == 'POST':
        form = CourseForm(request.POST, request.FILES)
        if form.is_valid():
            course = form.save(commit=False)
            course.created_by = request.user
            course.save()
            messages.success(request, 'Kurs yaradıldı.')
            return redirect('courses:detail', course_id=course.id)
    else:
        form = CourseForm()

    return render(request, 'courses/create.html', {'form': form})


@login_required
def purchase_request(request, course_id: int):
    if request.method != 'POST':
        return HttpResponseForbidden('POST tələb olunur.')

    course = get_object_or_404(Course, pk=course_id)
    if course.created_by_id == request.user.id:
        return HttpResponseForbidden('Öz kursunuzu ala bilməzsiniz.')

    try:
        PurchaseRequest.objects.create(course=course, student=request.user)
        messages.success(request, 'Alış sorğusu göndərildi. Müəllimin təsdiqini gözləyin.')
    except IntegrityError:
        messages.info(request, 'Bu kurs üçün artıq sorğu göndərmisiniz.')

    return redirect('courses:detail', course_id=course.id)


@login_required
def teacher_requests(request):
    if not getattr(request.user, 'is_teacher', False):
        return HttpResponseForbidden('Yalnız müəllimlər alış sorğularına baxa bilər.')

    requests_qs = (
        PurchaseRequest.objects
        .select_related('course', 'student')
        .filter(course__created_by=request.user)
        .order_by('-requested_at')
    )
    return render(request, 'courses/teacher_requests.html', {'requests': requests_qs})


@login_required
def purchase_decide(request, request_id: int, decision: str):
    if request.method != 'POST':
        return HttpResponseForbidden('POST tələb olunur.')

    if not getattr(request.user, 'is_teacher', False):
        return HttpResponseForbidden('Yalnız müəllimlər alış sorğularına baxa bilər.')

    pr = get_object_or_404(PurchaseRequest.objects.select_related('course'), pk=request_id)
    if pr.course.created_by_id != request.user.id:
        return HttpResponseForbidden('Yalnız öz kurslarınızı idarə edə bilərsiniz.')

    if decision not in {'approve', 'reject'}:
        messages.error(request, 'Yanlış seçim.')
        return redirect('courses:teacher_requests')

    pr.status = PurchaseRequest.Status.APPROVED if decision == 'approve' else PurchaseRequest.Status.REJECTED
    pr.decided_at = timezone.now()
    pr.save(update_fields=['status', 'decided_at'])
    messages.success(request, 'Sorğu yeniləndi.')
    return redirect('courses:teacher_requests')
