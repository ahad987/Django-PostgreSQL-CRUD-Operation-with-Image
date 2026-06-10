from django.shortcuts import render, redirect
from course_app.models import *

def home_page(request):

    

    return render(request, 'home.html')


def courses_page(request):

    data = CourseModel.objects.all()

    return render(request, 'courses.html', {'data':data})

def add_courses_page(request):

    if request.method == 'POST':
        title = request.POST.get('title')
        mark = request.POST.get('mark')
        department = request.POST.get('department')
        start_date = request.POST.get('start_date')
        course_image = request.FILES.get('course_image')

        CourseModel(
            title = title,
            mark = int(mark),
            department = department,
            start_date = start_date,
            course_image = course_image
        ).save()

        return redirect('courses')


    return render(request, 'add-courses.html')

def delete_courses(request, c_id):

    CourseModel.objects.get(id = c_id).delete()

    return redirect('courses')

def edit_courses(request, c_id):

    data = CourseModel.objects.get(id = c_id)

    if request.method == 'POST':
        title = request.POST.get('title')
        mark = request.POST.get('mark')
        department = request.POST.get('department')
        start_date = request.POST.get('start_date')
        course_image = request.FILES.get('course_image')
    
        data.title = title
        data.mark = int(mark)
        data.department = department
        data.start_date = start_date
        if course_image:
            data.course_image = course_image
        data.save()

        return redirect('courses')


    return render(request, 'edit-courses.html', {'data': data})