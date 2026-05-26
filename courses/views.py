from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Course, Category

def home(request):
    """Homepage showing featured courses"""
    courses = Course.objects.all()[:6]  # Show 6 courses
    categories = Category.objects.all()
    return render(request, 'courses/home.html', {
        'courses': courses,
        'categories': categories
    })

def course_list(request):
    """List all courses"""
    courses = Course.objects.all()
    return render(request, 'courses/course_list.html', {'courses': courses})

def course_detail(request, slug):
    """Course detail page"""
    course = get_object_or_404(Course, slug=slug)
    is_enrolled = course.students.filter(id=request.user.id).exists() if request.user.is_authenticated else False
    return render(request, 'courses/course_detail.html', {
        'course': course,
        'is_enrolled': is_enrolled
    })

@login_required
def enroll_course(request, slug):
    """Enroll in a course"""
    course = get_object_or_404(Course, slug=slug)
    course.students.add(request.user)
    return render(request, 'courses/enroll_success.html', {'course': course})