from django.db import models


class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    country = models.CharField(max_length=100)
    message = models.TextField()

    def __str__(self):
        return self.name


class TrialBooking(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    country = models.CharField(max_length=100)
    course = models.CharField(max_length=100)
    preferred_time = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.name