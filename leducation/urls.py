from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('admin/', admin.site.urls),

    # Accounts
    path('accounts/', include('accounts.urls')),

    # Lectures
    path('lectures/', include('lectures.urls')),

    # Courses
    path('courses/', include('courses.urls')),

    # Quizzes
    path('quizzes/', include('quizzes.urls')),

    # 🔥 CHAT SİSTEMİ (YENİ)
    path('chat/', include('chat.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
