from django.shortcuts import render, redirect
from .models import *
from .forms import ContectForm
from django.contrib import messages

# Create your views here.
def index(request):
    abouts=About.objects.first()
    skill=Skills.objects.all()
    eductions=Eduction.objects.all()
    experinces=Experince.objects.all()
    if request.method == "POST":
        form = ContectForm(request.POST)
        if form.is_valid():
            form.save()  # Agar ModelForm hai
            messages.success(request, "✅ Your message has been sent successfully!")
            return redirect('index')   # reload karke success message show karega
            # messages.success(request, "Your message has been sent successfully!")
          
    else:
        form = ContectForm()
    
    return render(request,'index.html',{'abouts':abouts,'skill':skill,'eductions':eductions,'experinces':experinces,'form': form,})


