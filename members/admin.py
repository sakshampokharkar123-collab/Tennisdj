from django.contrib import admin
from .models import members

class MemberAdmin(admin.ModelAdmin):
    list_display = ("firstname", "lastname")
admin.site.register(members)
# Register your models here.
