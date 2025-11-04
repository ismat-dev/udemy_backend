from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('users/', include('apps.users.urls')),
    path('catalog/', include('apps.catalog.urls')),
    path('core/', include('apps.core.urls')),
    path('orders/', include('apps.orders.urls')),
    path('billing/', include('apps.billing.urls')),


] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
