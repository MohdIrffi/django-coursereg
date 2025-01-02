from django.db import models
from django.conf import settings


class Staff(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
    )
    department = models.CharField(max_length=100)

    def __str__(self):
        return str(self.user.first_name) + ' ' + str(self.user.last_name)


class Course(models.Model):
    user = models.ManyToManyField(settings.AUTH_USER_MODEL, through='Application')
    cname = models.CharField(max_length=255)
    cstarttime = models.TimeField()
    cendtime = models.TimeField()
    cdate = models.DateField()
    cvenue = models.CharField(max_length=150)
    corganizer = models.CharField(max_length=100, blank=True, null=True)
    cdesc = models.CharField(max_length=255, blank=True, null=True)
    cbudget = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    cfield = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return(f"{self.cname}")
    
class Application(models.Model):
    course = models.ForeignKey(Course, blank = True, null=True, on_delete=models.CASCADE)
    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    date_applied = models.DateTimeField(auto_now_add=True)
    
    status_choices = (
        ('A', 'Approved'),
        ('R', 'Rejected'),
        ('P', 'Pending'),
    )
    status = models.CharField(max_length=1, choices=status_choices, default='P')

    def __str__(self):
        return(f"{self.user.first_name} - {self.course} - {self.get_status_display()}")
    