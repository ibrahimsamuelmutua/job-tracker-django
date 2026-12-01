
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('tracker.urls')), # THis line tells the project, for anything else, look  in the app's urls.py file
]
