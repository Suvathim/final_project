from django.shortcuts import render,HttpResponse,redirect
from base.models import category,Articles
from base.forms import RegiterationForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import auth
from django.contrib.auth.decorators import login_required
# Create your views here.

def home (request):
    context={
        
        'articles':Articles.objects.filter(status='published',is_trending=True).order_by('-updated_at'),
        'not_trending_articles':Articles.objects.filter(status='published',is_trending=False)
    }

    return render(request,'home.html',context)


def category_page(request,cat):
    category_obj=category.objects.get(category_name=cat)
    context={
        'articles':Articles.objects.filter(category=category_obj.id),
        
    }
    return render(request,'category.html',context)

@login_required(login_url='login page')
def single_article(request,info):
    context={
        'article':Articles.objects.get(slug=info)
    }
    return render(request,'single_article.html',context)

def register(request):
    if request.method=='POST':
        form=RegiterationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login page')
        else:
            return render(request,'register.html',{'form':form})
    form=RegiterationForm()
    return render(request,'register.html',{'form':form})
    
def user_login(request):
    if request.method=='POST':
        form=AuthenticationForm(request,request.POST)
        if form.is_valid():
            username=form.cleaned_data['username']
            password=form.cleaned_data['password']
            user=auth.authenticate(username=username,password=password)
            if user is not None:
                auth.login(request,user)
                return redirect('home')
        else:
            return render(request,'login.html',{'form':form})
    form=AuthenticationForm()
    return render(request,'login.html',{'form':form})

def user_logout(request):
    auth.logout(request)
    return redirect('home')
# def temp1(request):
