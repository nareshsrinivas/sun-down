from django.contrib import admin
from .models import *

class UserAdmin(admin.ModelAdmin):
    list_display =['username','password','email']
admin.site.register(User,UserAdmin)
class orderAdmin(admin.ModelAdmin):
    list_display = ['user']
admin.site.register(Order,orderAdmin)