
from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from silant_app.views import dashboard, machine_list, machine_detail, service_list, claim_list, public_search

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', auth_views.LoginView.as_view(template_name='service/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('', dashboard, name='dashboard'),
    path('machines/', machine_list, name='machine_list'),
    path('machines/<int:pk>/', machine_detail, name='machine_detail'),
    path('service/', service_list, name='service_list'),
    path('claims/', claim_list, name='claim_list'),
    path('public/', public_search, name='public_search'),
]
