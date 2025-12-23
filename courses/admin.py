from django.contrib import admin

from .models import Course, PurchaseRequest

admin.site.register(Course)
admin.site.register(PurchaseRequest)
