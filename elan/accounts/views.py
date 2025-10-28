# accounts/views.py
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from accounts.models import CustomUser

def signup_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        full_name = request.POST.get('full_name')
        phone_number = request.POST.get('phone')
        password = request.POST.get('password')

        if not email:
            messages.error(request, "Email is required")
            return redirect("signup")
        
        if not full_name : 
            messages.error(request,"Full name is required")
            return redirect("signup")
            
        if not phone_number : 
            messages.error(request,"Phone number is required")
            return redirect("signup")

        if not password : 
            messages.error(request,"Password is required")
            return redirect("signup")
        
        if CustomUser.objects.filter(email__iexact=email).exists():
            messages.error(request,"Email already exists")
            return redirect("signup")
        
        if len(password) < 8 :
            messages.error(request,"Password should be min 8 characters")
            return redirect("signup")
        
        #todo validation.....

        CustomUser.objects.create_user(
            email = email,
            full_name = full_name,
            phone = phone_number,
            password = password
        )

        messages.success(request,"Account Created Successfully")
        return redirect("login")
    
    return render(request,'signup_page.html')


def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = authenticate(request, email=email, password=password)
        if user is not None:
            login(request, user) #session
            messages.success(request, "Logged in successfully.")
            return redirect('home')  
        else:
            messages.error(request, "Invalid email or password.")
            return redirect('login')

    return render(request, 'login_page.html')


def logout_view(request):
    user = request.user
    if user.is_admin or user.is_staff:
        logout(request)  # session kill
        messages.info(request, "You have been logged out.")
        return redirect('adminlogin')
    logout(request)  # session kill
    messages.info(request, "You have been logged out.")
    return redirect('login')



def home_page_view(request):
    return render(request,'home.html')


def adminlogin_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = authenticate(request, email=email, password=password)
        if user is None and not user.is_admin :
            messages.error(request, "Invalid email or password.")
            return redirect('adminlogin')
        elif user is not None and not user.is_admin:
            messages.error(request,"User is not Authorized as Admin")
            return redirect('adminlogin')
        else:
            login(request, user) #session
            messages.success(request, "Logged in successfully.")
            return redirect('admin_dashboard')

    return render(request, 'admin_login_page.html')


def admin_dashboard_view(request):
    return render(request,'admin_dashboard.html')


