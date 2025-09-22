from django.contrib.gis.db import models  # if PostGIS enabled
# If you don’t want PostGIS yet, replace with: from django.db import models

class Stop(models.Model):
    name = models.CharField(max_length=200)
    location = models.PointField(srid=4326)  # (lat, lon)

    def __str__(self):
        return self.name


class Route(models.Model):
    name = models.CharField(max_length=200)
    geometry = models.LineStringField(srid=4326)  # bus route polyline
    stops = models.ManyToManyField(Stop, through='RouteStop', related_name='routes')

    def __str__(self):
        return self.name


class RouteStop(models.Model):
    route = models.ForeignKey(Route, on_delete=models.CASCADE)
    stop = models.ForeignKey(Stop, on_delete=models.CASCADE)
    seq = models.PositiveIntegerField()  # order of stop in route

    class Meta:
        ordering = ['seq']


class Bus(models.Model):
    vehicle_id = models.CharField(max_length=100, unique=True)
    registration = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return self.vehicle_id


class Trip(models.Model):
    route = models.ForeignKey(Route, on_delete=models.PROTECT)
    bus = models.ForeignKey(Bus, on_delete=models.SET_NULL, null=True)
    start_time = models.DateTimeField()
    active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.bus} on {self.route} ({self.start_time})"


class LocationPing(models.Model):
    trip = models.ForeignKey(Trip, on_delete=models.CASCADE)
    timestamp = models.DateTimeField(auto_now_add=True)
    point = models.PointField(srid=4326)
    speed = models.FloatField(null=True, blank=True)  # km/h
    heading = models.FloatField(null=True, blank=True)

    class Meta:
        ordering = ['-timestamp']

