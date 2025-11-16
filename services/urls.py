from rest_framework.routers import DefaultRouter
from .views import PublicServiceViewSet, AdminServiceViewSet

router = DefaultRouter()
router.register(r'services', PublicServiceViewSet, basename='services')
router.register(r'admin/services', AdminServiceViewSet, basename='admin-services')

urlpatterns = router.urls
