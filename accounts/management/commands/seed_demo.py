from __future__ import annotations

from io import BytesIO

from django.conf import settings
from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand

from accounts.models import User
from courses.models import Course
from lectures.models import Lecture
from quizzes.models import Choice, Question, Quiz


class Command(BaseCommand):
    help = "Demo üçün nümunə müəllim/tələbə, mühazirələr və kurslar yaradır."

    def add_arguments(self, parser):
        parser.add_argument(
            '--force',
            action='store_true',
            help='Movcud demo muhazireleri (eyni basliqlilar) silib yeniden yaradir (PDF).',
        )

    def handle(self, *args, **options):
        force: bool = bool(options.get('force'))

        teacher, teacher_created = User.objects.get_or_create(
            username="teacher1",
            defaults={"role": User.Role.TEACHER, "email": "teacher1@example.com"},
        )
        if teacher_created:
            teacher.set_password("teacher1")
            teacher.save(update_fields=["password"])

        student, student_created = User.objects.get_or_create(
            username="student1",
            defaults={"role": User.Role.STUDENT, "email": "student1@example.com"},
        )
        if student_created:
            student.set_password("student1")
            student.save(update_fields=["password"])

        lecture_files = [
            ("Python-a giriş", "Bu demo mühazirə faylıdır."),
            ("Django əsasları", "Model, View, Template anlayışları."),
            ("SQL və DB", "Sorğular, cədvəllər və əlaqələr."),
        ]

        for title, body in lecture_files:
            lecture = Lecture.objects.filter(title=title, created_by=teacher).first()
            if lecture is not None and not force:
                continue

            if lecture is not None and force:
                if lecture.file:
                    lecture.file.delete(save=False)
            else:
                lecture = Lecture(title=title, created_by=teacher)

            lecture.description = body

            # DOCX (demo) yarat
            from docx import Document

            doc = Document()
            doc.add_heading(title, level=1)
            doc.add_paragraph(body)
            doc.add_paragraph("LEducation Demo Lecture")

            buf = BytesIO()
            doc.save(buf)
            buf.seek(0)
            lecture.file.save(f"{title}.docx", ContentFile(buf.read()), save=True)

        for i, (title, desc, price) in enumerate(
            [
                ("Python Bootcamp", "Sıfırdan Python öyrən və praktika et.", "29.90"),
                ("Django ilə Web", "Django ilə real layihə quruluşu (auth, upload, admin).", "39.90"),
                ("SQL Master", "SQL biliklərini gücləndir: SELECT, JOIN, GROUP BY.", "19.90"),
                ("Git & GitHub", "Versiya nəzarəti, branch, merge və PR axını.", "14.90"),
                ("HTML & CSS", "Frontend əsasları: layout, responsive dizayn.", "12.90"),
                ("JavaScript Basics", "DOM, fetch, event-lər və əsas JS məntiqi.", "17.90"),
                ("REST API", "REST prinsipləri, status code-lar, auth yanaşmaları.", "21.90"),
                ("Alqoritmlər", "Big-O, sorting, searching, data structures giriş.", "24.90"),
            ],
            start=1,
        ):
            course, created = Course.objects.get_or_create(
                title=title,
                created_by=teacher,
                defaults={"description": desc, "price": price},
            )
            if not created and course.cover_image:
                continue

            # cover şəkli (demo) yarat
            try:
                from PIL import Image, ImageDraw

                img = Image.new("RGB", (1280, 720), color=(15, 23, 42))
                draw = ImageDraw.Draw(img)
                draw.text((60, 60), title, fill=(255, 255, 255))
                draw.text((60, 140), "LEducation Demo", fill=(203, 213, 225))

                buf = BytesIO()
                img.save(buf, format="PNG")
                buf.seek(0)
                course.cover_image.save(f"course_{i}.png", ContentFile(buf.read()), save=True)
            except Exception:
                # pillow yoxdursa sadəcə cover-siz qalsın
                pass

        quiz, _quiz_created = Quiz.objects.get_or_create(
            title="Python əsasları - Demo Quiz",
            created_by=teacher,
            defaults={
                "description": "Python əsas anlayışları üzrə qısa yoxlama.",
                "is_published": True,
            },
        )

        if quiz.questions.count() == 0:
            q1 = Question.objects.create(quiz=quiz, text="Python-da siyahı (list) hansı mötərizələrlə yazılır?", order=1)
            Choice.objects.create(question=q1, text="[]", is_correct=True)
            Choice.objects.create(question=q1, text="{}", is_correct=False)
            Choice.objects.create(question=q1, text="()", is_correct=False)

            q2 = Question.objects.create(quiz=quiz, text="Django-da ORM nə üçündür?", order=2)
            Choice.objects.create(question=q2, text="Verilənlər bazası ilə işləmək üçün", is_correct=True)
            Choice.objects.create(question=q2, text="Şəkil redaktəsi üçün", is_correct=False)
            Choice.objects.create(question=q2, text="Serveri söndürmək üçün", is_correct=False)

            q3 = Question.objects.create(quiz=quiz, text="HTTP status 404 nə deməkdir?", order=3)
            Choice.objects.create(question=q3, text="Tapılmadı", is_correct=True)
            Choice.objects.create(question=q3, text="Uğurlu", is_correct=False)
            Choice.objects.create(question=q3, text="Server xətası", is_correct=False)

        self.stdout.write(self.style.SUCCESS("Demo melumatlar yaradildi."))
        self.stdout.write("Login melumatlari:")
        self.stdout.write("- muellim: teacher1 / teacher1")
        self.stdout.write("- telebe: student1 / student1")
        self.stdout.write(f"MEDIA_ROOT: {settings.MEDIA_ROOT}")
