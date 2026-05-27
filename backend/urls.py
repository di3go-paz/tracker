from django.contrib import admin
from django.urls import path, include
from tracker import urls as tracker_urls

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(tracker_urls)),
]
