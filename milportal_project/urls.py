from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from dashboard.views import dashboard

urlpatterns = [
    path('admin/', admin.site.urls),

    # Auth
    path('accounts/', include('django.contrib.auth.urls')),

    # Apps
    path('', include('inventory.urls')),
    path('users/', include('users.urls')),

    # Dashboard (ONLY ONE SOURCE)
    path('dashboard/', dashboard, name='dashboard'),
]

# Static + Media
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)