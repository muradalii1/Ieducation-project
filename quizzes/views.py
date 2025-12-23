from __future__ import annotations

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods

from .models import Answer, Choice, Quiz, Submission, QuizComment


def quiz_list(request):
    quizzes = Quiz.objects.filter(is_published=True).prefetch_related('questions')
    return render(request, 'quizzes/list.html', {'quizzes': quizzes})


@login_required
def quiz_take(request, quiz_id: int):
    if getattr(request.user, 'role', None) != 'student':
        return HttpResponseForbidden('Quiz yazmaq üçün tələbə hesabı lazımdır.')

    quiz = get_object_or_404(
        Quiz.objects.filter(is_published=True).select_related('created_by'),
        pk=quiz_id,
    )

    # Check if user already has a submission for this quiz
    existing_submission = (
        Submission.objects
        .filter(quiz=quiz, student=request.user)
        .order_by('-submitted_at')
        .first()
    )

    # If submission exists, redirect to result page
    if existing_submission:
        messages.info(request, 'Siz bu quizi artıq tamamlamısınız.')
        return redirect('quizzes:result', submission_id=existing_submission.id)

    questions = list(quiz.questions.prefetch_related('choices').all())

    if request.method == 'POST':
        with transaction.atomic():
            submission = Submission.objects.create(
                quiz=quiz,
                student=request.user,
                total=len(questions),
            )

            score = 0
            for q in questions:
                selected_id = request.POST.get(f"q_{q.id}")
                selected_choice = None
                if selected_id:
                    selected_choice = (
                        Choice.objects.filter(pk=selected_id, question=q)
                        .only('id', 'is_correct')
                        .first()
                    )
                Answer.objects.create(
                    submission=submission,
                    question=q,
                    selected_choice=selected_choice,
                )
                if selected_choice and selected_choice.is_correct:
                    score += 1

            submission.score = score
            submission.save(update_fields=['score'])

        messages.success(request, 'Quiz tamamlandı. Nəticəyə baxın.')
        return redirect('quizzes:result', submission_id=submission.id)

    return render(request, 'quizzes/take.html', {'quiz': quiz, 'questions': questions})


@login_required
@login_required
def quiz_result(request, submission_id: int):
    submission = get_object_or_404(
        Submission.objects.select_related('quiz', 'student'),
        pk=submission_id,
    )
    if submission.student_id != request.user.id:
        return HttpResponseForbidden('Bu nəticəyə baxmaq icazəniz yoxdur.')

    answers = (
        submission.answers
        .select_related('question', 'selected_choice')
        .prefetch_related('question__choices')
        .all()
    )

    items = []
    for ans in answers:
        correct_choice = next((c for c in ans.question.choices.all() if c.is_correct), None)
        selected_text = ans.selected_choice.text if ans.selected_choice else None
        correct_text = correct_choice.text if correct_choice else ''
        is_correct = bool(ans.selected_choice_id and correct_choice and ans.selected_choice_id == correct_choice.id)
        items.append(
            {
                'question': ans.question,
                'selected_text': selected_text,
                'correct_text': correct_text,
                'is_correct': is_correct,
            }
        )

    # Handle comment submission
    if request.method == 'POST' and 'comment_text' in request.POST:
        comment_text = request.POST.get('comment_text', '').strip()
        parent_id = request.POST.get('parent_id')
        if comment_text:
            parent = QuizComment.objects.get(id=parent_id) if parent_id else None
            QuizComment.objects.create(
                quiz=submission.quiz,
                user=request.user,
                text=comment_text,
                parent=parent
            )
            messages.success(request, 'Şərhiniz əlavə edildi!')
            return redirect('quizzes:result', submission_id=submission_id)

    # Get all comments for this quiz
    comments = (
        QuizComment.objects
        .filter(quiz=submission.quiz, parent__isnull=True)
        .select_related('user')
        .prefetch_related('replies__user')
        .order_by('created_at')
    )

    return render(request, 'quizzes/result.html', {
        'submission': submission,
        'items': items,
        'comments': comments
    })
