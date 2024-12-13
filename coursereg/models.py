
from django.db import models
from django.contrib.auth.models import User

class Staff(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    department = models.CharField(max_length=100)


class Course(models.Model):
    staff = models.ManyToManyField(Staff)
    cname = models.CharField(max_length=255)
    cstarttime = models.TimeField()
    cendtime = models.TimeField()
    cdate = models.DateField()
    cvenue = models.CharField(max_length=150)
    corganizer = models.CharField(max_length=100, blank=True, null=True)
    cdesc = models.CharField(max_length=255, blank=True, null=True)






