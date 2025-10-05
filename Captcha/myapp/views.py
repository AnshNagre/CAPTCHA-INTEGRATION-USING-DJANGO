from django.shortcuts import render
from .forms import StudentForm   

def home(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():

            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            phone = form.cleaned_data['phone']
            dob = form.cleaned_data['dob']
            gender = form.cleaned_data['gender']
            course = form.cleaned_data['course']
            address = form.cleaned_data['address']


            context = {
                "name": name,
                "email": email,
                "phone": phone,
                "dob": dob,
                "gender": gender,
                "course": course,
                "address": address,
            }
            return render(request, "success.html", context)
    else:
        form = StudentForm()

    return render(request, "home.html", {"form": form})
