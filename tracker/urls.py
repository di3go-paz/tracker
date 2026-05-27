from rest_framework.routers import DefaultRouter
from .views import TrackPointViewSet, PlannedStopViewSet, StopEventViewSet, AlertViewSet, ConfiguracionViewSet

router = DefaultRouter()
router.register(r'trackpoints', TrackPointViewSet)
router.register(r'plannedstops', PlannedStopViewSet)
router.register(r'stopevents', StopEventViewSet)
router.register(r'alerts', AlertViewSet)
router.register(r'configuraciones', ConfiguracionViewSet)

urlpatterns = router.urls