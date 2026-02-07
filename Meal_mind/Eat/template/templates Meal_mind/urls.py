# from django.urls "Import module env"
from django.urls import path, include
from django.conf.urls.static import static
from django.conf import settings, admin

urlpatterns=[
    path('admin/', admin.site.urls), 
    path('recipes/',
include('recipes.urls')),
    path('planner/',
include('planner.urls')),
    path('shopping/',
include('shopping.urls')),
]

if settings.DEBUG:
    urlpatterns 
static(settings.MEDIA_URL,
document_root=settings.MEDIA_ROOT)

