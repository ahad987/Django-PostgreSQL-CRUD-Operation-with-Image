from django.urls import path
from course_app.views import *

urlpatterns = [
    path('', home_page, name='home'),
    path('courses/', courses_page, name='courses'),
    path('add-courses/', add_courses_page, name='add_courses'),
    path('dlt-course/<str:c_id>', delete_courses, name='delete_courses'),
    path('edt-course/<str:c_id>', edit_courses, name='edit_courses'),
]