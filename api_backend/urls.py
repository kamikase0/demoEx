# config/urls.py
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from cotizaciones.views import (
    ClienteViewSet, 
    CotizacionViewSet, 
    ConfiguracionGeneralViewSet,
    obtener_tasa_binance_api
    # NOTA: No importes crear_cotizacion aquí si no existe
)

router = DefaultRouter()
router.register(r'clientes', ClienteViewSet, basename='cliente')
router.register(r'cotizaciones', CotizacionViewSet, basename='cotizacion')
router.register(r'configuracion', ConfiguracionGeneralViewSet, basename='configuracion')

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # API endpoints
    path('api/', include(router.urls)),
    path('api/tasa-binance/', obtener_tasa_binance_api, name='tasa-binance'),
    
    # JWT Authentication
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    # ELIMINA o COMENTA esta línea porque la vista no existe:
    # path('api/crear-cotizacion/', crear_cotizacion, name='crear_cotizacion'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)