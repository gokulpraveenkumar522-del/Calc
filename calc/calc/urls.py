from django.contrib import admin
from django.urls import path
from calculator import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.calculator_home, name='calculator_home'),
    path('calc.html', views.calculator_home, name='calc'),
]
