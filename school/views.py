from django.shortcuts import render
from school.models  import Student
from django.db.models import Q

# Create your views here.
def home (request):
    # student_data=Student.objects.filter(Q(id=2)&Q(roll=3))
    # student_data=Student.objects.filter(Q(id=2)|Q(city="Karachi"))
    # student_data=Student.objects.filter(~Q(id=2))
    #student_data=Student.objects.filter(Q(city="Karachi")&Q(marks__gte=78))
    student_data=Student.objects.filter(Q(city="Karachi")&Q(marks__gte=40))
    




    context={"student_data":student_data}
    return render(request,'school/home.html',context)
