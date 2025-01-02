from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('logout/', views.logout_user, name='logout'),
    path('register/', views.register_user, name='register'),
    path('update_user/', views.update_user, name='update_user'),
    path('user_course/', views.user_course, name='user_course'),
    path('delete_application/<int:course_id>/', views.delete_application, name='delete_application'),
    path('apply/<int:course_id>/', views.apply, name='apply'),
    path('course_detail/<int:course_id>/', views.course_detail, name='course_detail'),
    path('all_courses/', views.all_courses, name='all_courses'),
]
