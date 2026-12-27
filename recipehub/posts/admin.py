from django.contrib import admin
from .models import Comment, Category, Recipe


admin.site.register(Category)
admin.site.register(Recipe)
admin.site.register(Comment)
# Register your models here.
