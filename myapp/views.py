from django.shortcuts import render, redirect, get_object_or_404
from .models import User

def create_user(request):
    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        user = User(name=name, email=email)
        user.save()
        return redirect('user_list')
    return render(request, 'create_user.html')


def user_list(request):                   
    users = User.objects.all()
    return render(request, 'user_list.html', {'users': users})


def update_user(request, pk):
    user = User.objects.get(id=pk)
    if request.method == 'POST':
        user.name = request.POST['name']
        user.email = request.POST['email']
        user.save()
        return redirect('user_list')
    return render(request, 'update_user.html', {'user': user})


def delete_user(request, pk):
    user = get_object_or_404(User, id=pk)
    if request.method == "POST":
        user.delete()
        return redirect('user_list')
    return render(request, 'delete_user.html', {'user': user})
