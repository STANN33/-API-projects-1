from django.shortcuts import render

def home(request):
    return render(request, 'student_portal/home.html')

def about(request):
    return render(request, 'student_portal/about.html')
