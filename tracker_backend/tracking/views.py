from rest_framework import viewsets
from .models import Stop, Route, Bus, Trip, LocationPing
from .serializers import StopSerializer, RouteSerializer, BusSerializer, TripSerializer, LocationPingSerializer

class StopViewSet(viewsets.ModelViewSet):
    queryset = Stop.objects.all()
    serializer_class = StopSerializer

class RouteViewSet(viewsets.ModelViewSet):
    queryset = Route.objects.all()
    serializer_class = RouteSerializer

class BusViewSet(viewsets.ModelViewSet):
    queryset = Bus.objects.all()
    serializer_class = BusSerializer

class TripViewSet(viewsets.ModelViewSet):
    queryset = Trip.objects.all()
    serializer_class = TripSerializer

class LocationPingViewSet(viewsets.ModelViewSet):
    queryset = LocationPing.objects.all()
    serializer_class = LocationPingSerializer
