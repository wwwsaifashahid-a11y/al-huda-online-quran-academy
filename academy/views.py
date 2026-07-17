from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Contact, TrialBooking


def home(request):

    if request.method == "POST":

        # Contact Form
        if request.POST.get("form_type") == "contact":

            Contact.objects.create(
                name=request.POST.get("name"),
                email=request.POST.get("email"),
                phone=request.POST.get("phone"),

                country=request.POST.get("country"),
                message=request.POST.get("message"),
            )

            messages.success(request, "Your message has been sent successfully!")

        # Trial Booking Form
        elif request.POST.get("form_type") == "trial":

            TrialBooking.objects.create(
                name=request.POST.get("name"),
                email=request.POST.get("email"),
                phone=request.POST.get("phone"),
                country=request.POST.get("country"),
                course=request.POST.get("course"),
                preferred_time=request.POST.get("preferred_time"),
            )

            request.post("http://localhost:5678/webhook-test/Quran Academy form", data={
                "name": request.POST.get("name"),
                 "email": request.POST.get("email"),
                 "phone": request.POST.get("phone"),
                 "country": request.POST.get("country"),
                "course": request.POST.get("course"),
                "preferred_time": request.POST.get("preferred_time"),
              })

            messages.success(request, "Your free trial request has been submitted successfully!")

        return redirect("/")

    return render(request, "index.html")