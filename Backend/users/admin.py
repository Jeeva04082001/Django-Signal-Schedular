from django.contrib import admin
from .models import User

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'username', 'email', 'department', 'is_active', 'created_at')
    search_fields = ('username', 'email')
    list_filter = ('department', 'is_active')



# admin.site.register(User, UserAdmin)
