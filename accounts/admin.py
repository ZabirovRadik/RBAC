from django.contrib import admin
from django.contrib.auth.models import Group as AuthGroup
from .models import Profile, Role

admin.site.unregister(AuthGroup)

@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ('group', 'level', 'description')

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'role', 'phone_number')

admin.site.register(AuthGroup)