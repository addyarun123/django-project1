from django.shortcuts import render,redirect
from django.db.models import Avg
from members.models import Member
from datetime import date,timedelta
from django.contrib.auth import authenticate, login as auth_login,logout as auth_logout
from .forms import RegisterForm,LoginForm
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
# Create your views here.

def home(request):
    total_employees = Member.objects.count()

    departments = Member.objects.values_list(
        'department',flat=True
    ).distinct().count()

    avg_salary = Member.objects.aggregate(
        Avg('salary')
    )['salary__avg']

    recent_joiners = Member.objects.filter(
        joined_date__gte = date.today()- timedelta(days=7)
    ).count()

    recent_employees = Member.objects.order_by('-joined_date')[::5]

    context={
        'total_employees':total_employees,
        'departments':departments,
        'avg_salary':round(avg_salary or 0),
        'recent_joiners':recent_joiners,
        'recent_employees':recent_employees
    }
    print('home page hint')
    return render(request,'members/home.html',context)

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(username=username, password=password)

        if user is not None:
            auth_login(request, user)
            return redirect("home")
        else:
            return render(request, "members/login.html", {
                "error": "Invalid username or password"
            })

    return render(request, "members/login.html")

def register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect("register/")

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(request, "Registration successful. Please login.")
        return redirect("login")

    return render(request, "members/register.html")


def show_record(request):
    records = Member.objects.all()
    context ={
        'data':records
    }
    return render(request,'members/show_record.html',context)

@login_required(login_url='login')
def admin_record(request):
    if not request.user.is_superuser:
        return HttpResponseForbidden("<h1>You are not allowed to access this page</h1>")
    records= Member.objects.all()
    search = request.GET.get('search')
    department = request.GET.get('department')
    if search:
        records=records.filter(firstname__icontains=search)
    if department:
        records = records.filter(department=department)
    
    departments = Member.objects.values_list(
        'department',flat=True
    ).distinct()

    return render(request,'members/admin_record.html',{'data':records,'departments':departments})

def modifiy_record(request,id):
    member = Member.objects.get(id=id)
    if request.method == "POST":
        member.firstname = request.POST['firstname']
        member.lastname = request.POST['lastname']
        member.email = request.POST['email']
        member.department = request.POST['department']
        member.salary = request.POST['salary']
        member.joined_date = request.POST['joined_date']
        member.save()
        return redirect('adminview')
    return render(request,'members/modifiy_record.html',{'member':member})


def delete_record(request,id):
    record = Member.objects.get(id=id)
    record.delete()
    return redirect('adminview')

@login_required(login_url='login')
def add_record(request):
    if request.method == "POST":
        Member.objects.create(
            firstname = request.POST['firstname'],
            lastname = request.POST['lastname'],
            email = request.POST['email'],
            department = request.POST['department'],
            salary = request.POST['salary'],
            joined_date = request.POST['joined_date'],
        )
        return redirect('showrecord')
    return render(request,'members/add_record.html')

def logout_view(request):
    if request.method == 'POST':
        auth_logout(request)
    return redirect('home')


    
