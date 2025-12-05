from django.contrib import admin
from .models import Category, Skill, ProviderProfile

admin.site.register(Category)
admin.site.register(Skill)
admin.site.register(ProviderProfile)