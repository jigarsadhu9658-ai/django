from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.core.files.storage import FileSystemStorage
from django.conf.urls.static import static
from django.conf import settings

# Create your views here.
def homepageview(request):
    return render(request, 'home.html')

def aboutpageview(request):
    return render(request, 'about.html')

def contactpageview(request):
    return render(request, 'contact.html')


def formpageview(request):
    return render(request,'form.html')

def formpageprocess(request):
    a = request.POST["txt1"]

    myfile = request.FILES['file123']
    fs = FileSystemStorage()
    myfileupload = fs.save(myfile.name, myfile)
    uploaded_file_url =fs.url(myfileupload)
    print("URL: " + uploaded_file_url)
    return redirect(formpageview)



