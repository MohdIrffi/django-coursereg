from django.contrib import admin
from .models import Course, Staff, Application

class ApplicationInline(admin.TabularInline):
    model = Application

class CourseAdmin(admin.ModelAdmin):
    inlines = [
        ApplicationInline,
    ]
    list_display = ('cname', 'cdate', 'cstarttime', 'cendtime', 'cvenue', 'corganizer')
    list_filter = ('cdate', 'cvenue')
    search_fields = ('cname', 'cdate', 'cvenue')

class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('user__first_name', 'course', 'date_applied', 'status')
    list_filter = ('status', 'date_applied','course')
    search_fields = ('course', 'user')


#Show the courses applied by the staff in the staff admin page
class CourseInline(admin.TabularInline):
    model = Course.user.through

class StaffAdmin(admin.ModelAdmin):

    list_display = ('user', 'department')
    list_filter = ('department',)
    search_fields = ('user', 'department')



# Register your models here.
admin.site.register(Course, CourseAdmin)
admin.site.register(Staff, StaffAdmin)
admin.site.register(Application, ApplicationAdmin)
