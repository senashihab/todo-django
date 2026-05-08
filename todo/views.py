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


def delete(request, id):

    data = task.objects.get(id=id)
    data.delete()

    return redirect('/')

def update(request, id):
    tasks=task.objects.filter(id=id).first()
    tasks.completed=not tasks.completed
    tasks.save()
    return redirect('/')