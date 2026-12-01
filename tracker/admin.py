from django.contrib import admin

# Register your models here.

from .models import Application

admin.site.register(Application) # This tells the admin to show the model and lets the user add, edit and delete entries.
