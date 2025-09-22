from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import StopViewSet, RouteViewSet, BusViewSet, TripViewSet, LocationPingViewSet

router = DefaultRouter()
router.register(r'stops', StopViewSet)
router.register(r'routes', RouteViewSet)
router.register(r'buses', BusViewSet)
router.register(r'trips', TripViewSet)
router.register(r'pings', LocationPingViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
