from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from api.views import ProductoViewSet

router = routers.DefaultRouter()
router.register(r'productos', ProductoViewSet)

# Create your urls here.
urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('', include('webapp.urls')),
]
