from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import RegisterForm,UpdateUserForm,UpdateStaffForm
from .models import Course, Application


def index(request):
    #Retrieve all courses from the database
    courses = Course.objects.all()

    #Log in functionality
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        #Check if the user is in the database
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('index')
        else:
            messages.error(request, 'Invalid username or password.')
            return redirect('index')
    else:
        return render(request, 'index.html', {'courses': courses })

def logout_user(request):
    logout(request)
    return redirect('index')

def register_user(request):    
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password1')
            user = authenticate(username=username, password=password)
            login(request, user)
            messages.success(request, 'Account was successfully created for ' + username)
            return redirect('index')
    else:
        form = RegisterForm()
        return render(request, 'register.html', {'form': form})
    return render(request, 'register.html', {'form': form})

def update_user(request):
    if request.method == 'POST':
        user_form = UpdateUserForm(request.POST, instance=request.user)
        staff_form = UpdateStaffForm(request.POST, instance=request.user.staff)
        if user_form.is_valid() and staff_form.is_valid():
            user_form.save()
            staff_form.save()
            messages.success(request, 'Account was successfully updated.')
            return redirect('index')
    else:
        user_form = UpdateUserForm(instance=request.user)
        staff_form = UpdateStaffForm(instance=request.user.staff)
    return render(request, 'update_user.html', {'user_form': user_form, 'staff_form': staff_form})


def apply(request, user_id, course_id):
    course = Course.objects.get(pk=course_id)
    #Check if user is already applied for the course
    if course.application_set.filter(staff_id=user_id,course_id=course_id).exists():
        messages.error(request, 'You have already applied for this course.')
        return redirect('user_course', user_id)
    else:
        course.application_set.create(staff_id=user_id,course_id=course_id)
        messages.success(request, 'Application submitted successfully.')
    return redirect('user_course', user_id)

def user_course(request, staff_id):
    #Check if user is authenticated
    if request.user.is_authenticated:
        user_applications = Application.objects.filter(staff_id=staff_id)
        return render(request, 'user_courses.html', {'user_applications': user_applications})
    else:
        messages.error(request, 'Please login to view your courses.')
        return redirect('index')
        
def delete_application(request, user_id, course_id):
    Application.objects.filter(staff_id=user_id, course_id=course_id).delete()
    messages.success(request, 'Application deleted successfully.')
    return redirect('user_course', user_id)

def course_detail(request, course_id):
    applications = Application.objects.filter(course_id=course_id)
    applications = applications.filter(staff_id=request.user.id).first()
    course = Course.objects.get(pk=course_id)
    return render(request, 'course_detail.html', {'course': course,'applications': applications})

