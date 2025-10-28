
from django.urls import path
from . import views

urlpatterns = [
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('home/', views.home_page_view, name='home'),
    path('adminlogin/', views.adminlogin_view, name='adminlogin'),
    path('admin-dashboard/', views.admin_dashboard_view, name='admin_dashboard'),
]
