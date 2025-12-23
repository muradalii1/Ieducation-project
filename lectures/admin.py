from django.contrib import admin

from .models import Comment, Lecture

admin.site.register(Lecture)
admin.site.register(Comment)
