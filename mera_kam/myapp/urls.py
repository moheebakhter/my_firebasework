from django.urls import path
from . import views

urlpatterns = [
    path("", views.reg, name="reg"),        # 👈 ab / par bhi reg chalega
    path("register/", views.reg, name="reg")
]
