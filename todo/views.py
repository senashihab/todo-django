from django.shortcuts import redirect, render
from .models import task

# Create your views here.

def index(request):

    tasks = task.objects.all()

    if request.method == 'POST':

        a = request.POST.get('title')
        b = request.POST.get('description')

        task.objects.create(
            title=a,
            description=b
        )

        return redirect('/')

    return render(request, 'demo.html', {'tasks': tasks})