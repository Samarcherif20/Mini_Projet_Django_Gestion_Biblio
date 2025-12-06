from django.contrib import admin
from django.urls import path, include  # Fixed import here

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('blog.urls')),  # Include blog app URLs
]
