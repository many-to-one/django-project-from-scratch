from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return render(request, 'users.html')
    # return HttpResponse("Hello from users app")
