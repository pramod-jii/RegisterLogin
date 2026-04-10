from django.shortcuts import render, redirect 
from django.http import HttpResponse

from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.contrib.auth import logout as auth_logout
from django.contrib.auth.decorators import login_required 
from django.views.decorators.cache import never_cache

# Create your views here.



def signupPage(request):
    
    if request.method == 'POST':
        name = request.POST.get('name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')

        if password != password2:
            return HttpResponse("Your Password is not same..")
        else:
            myUser = User.objects.create_user(username, email, password)
            print(name, username ,email, password, password2)
            myUser.save()
            return redirect('/login/')
        
    else:
        return render(request, 'accountapp/signupPage.html')
        



def loginPage(request):
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        MyUser = authenticate(request, username = username, password = password)
        
        if MyUser is not None:
            login(request, MyUser)
            return redirect('/dashboard/')
        else:
            return HttpResponse("Invalid username or Password...")
    return render(request, 'accountapp/loginPage.html')





@never_cache
@login_required(login_url='/login/')
def logout(request):
    auth_logout(request)
    return redirect('/login/')


@login_required(login_url='/login/')
def dashboard(request):
    
    #  ========  3 main  Koi bhi , ya ak bhi nahi 
    # myUser = request.user   # ✅ direct user milta hai
    # User.objects.get(id=request.user.id)
    # User.objects.get(username=request.user.username)


    # default  available
    return render(request, 'accountapp/dashboard.html')  # {'user':myUser}
