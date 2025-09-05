from django.shortcuts import render, redirect
from django.contrib import messages
from mera_kam.fire_config import db


def reg(request):
    if request.method== "POST":
        a = request.POST.get("name")
        b = request.POST.get("email")
        c = request.POST.get("Password")
        d = request.POST.get("phone")
        e = request.POST.get("Gender")
        t = request.POST.get("Address")



        db.collection("register").add({
        "Name" : a,
        "Email" : b,
        "Pass" : c,
        "phone" : d,
        "gen": e,
        "add": t,


        })

        messages.success(request, "Query has been Submitted")
        return redirect("reg")


    return render(request, "myapp/registration.html")