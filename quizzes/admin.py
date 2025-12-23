from django.contrib import admin

from .models import Choice, Question, Quiz, Submission, QuizComment


class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 0


class QuestionInline(admin.StackedInline):
    model = Question
    extra = 0


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_by', 'is_published', 'created_at')
    list_filter = ('is_published', 'created_at')
    search_fields = ('title',)
    inlines = (QuestionInline,)


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('quiz', 'order', 'text')
    list_filter = ('quiz',)
    search_fields = ('text',)
    inlines = (ChoiceInline,)


@admin.register(Choice)
class ChoiceAdmin(admin.ModelAdmin):
    list_display = ('question', 'text', 'is_correct')
    list_filter = ('is_correct',)
    search_fields = ('text',)


@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = ('quiz', 'student', 'score', 'total', 'submitted_at')
    list_filter = ('quiz', 'submitted_at')
    search_fields = ('student__username', 'quiz__title')


@admin.register(QuizComment)
class QuizCommentAdmin(admin.ModelAdmin):
    list_display = ('user', 'quiz', 'created_at', 'parent')
    list_filter = ('created_at',)
    search_fields = ('user__username', 'quiz__title', 'text')
    readonly_fields = ('created_at',)