from django.shortcuts import render
from inserttemp.models import Empinsert
from django.contrib import messages

def insertrecord(request):
    if request.POST.get('empname') and request.POST.get('email') and request.POST.get('country'):
        
        saverecord=Empinsert()
        saverecord.empname=request.POST.get('empname')
        saverecord.email=request.POST.get('email')
        saverecord.country=request.POST.get('country')
        saverecord.save()
        messages.success(request,'Record saved successfully')
        return render(request,'index.html')
    else:
        return render(request,'index.html')