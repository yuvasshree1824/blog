from django.shortcuts import render,redirect,get_object_or_404
import logging
from .models import Category, Post,About
from django.http import Http404
from .forms import ContactForm, PostForm,Register,Login
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login as auth_login,logout as auth_logout
from django.contrib import messages
from django.core.paginator import Paginator
# Create your views here.
#posts=[
#       {'id':1,'title':'post 1','content':'Traditional learning methods often rely on textbooks, lectures, and standard assessments, which can sometimes lead to disengagement among students.'},
#        {'id':2,'title':'post 2','content':'Content of post2'},
#        {'id':3,'title':'post 3','content':'Content of post 3'},
#        {'id':4,'title':'post 4','content':'Content of post 4'},     
#   ]
def index(request):
    blog_title="Blogs"
    allposts=Post.objects.all()
    paginator=Paginator(allposts,5)
    page_number=request.GET.get('page')
    page_obj=paginator.get_page(page_number)
    return render(request,"index.html",{"blog_title":blog_title,"page_obj":page_obj})
    #return HttpResponse("hello everyone")

def detail(request,slug):
    try:
        #post=next(item for item in posts if item['id']==int(post_id))
        post=Post.objects.get(slug=slug)
        related_posts=Post.objects.filter(category = post.category).exclude(pk=post.id)

    except Post.DoesNotExist:
        raise Http404('post Does not exist !!')
    #logger=logging.getLogger("TESTING")
    #logger.debug(f'post is  {post}')
    return render(request,"detail.html",{'post':post,'related_posts':related_posts})
def contact(request):
    if request.method=="POST":
        form=ContactForm(request.POST)
        name=request.POST.get('name')
        email=request.POST.get('email')
        message=request.POST.get('message')

        logger=logging.getLogger('TESTING')
        if form.is_valid():
            logger.debug(f"Post data is {form.cleaned_data['name']} {form.cleaned_data['email']} {form.cleaned_data['message']}")
            Successfull_message="Your mail has been sent!!"
            return render(request,"contact.html",{'form':form,'Successful_message':Successfull_message})
        else:
            logger.debug("form is invalid")
        return render(request,"contact.html",{'form':form,'name':name,'email':email,'message':message})
    return render(request,"contact.html")
def about(request):
    about_content=About.objects.first().content
    if about_content :
          return render(request,"about.html",{'about_content':about_content})
    else:
         Message="The about content is empty"
         return render(request,"about.html",{'Message':Message})

def register(request):
    if request.method=="POST":
        form=Register(request.POST)
        if form.is_valid():
            user=form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            messages.success(request,"Registered successfull")
            return redirect("login")
    else:
        form=Register()
    return render(request,"register.html",{"form":form})

def login(request):
    if request.method=="POST":
        form=Login(request.POST)
        if form.is_valid():
            username=form.cleaned_data['username']
            password=form.cleaned_data['password']
            user=authenticate(username=username,password=password)
            if user is not None:
                auth_login(request, user)
                return redirect("dashboard")  
            else:
                messages.error(request, "Invalid username or password")

    else:
        form=Login()

    return render(request,"login.html",{"form":form})

def logout(request):
    auth_logout(request)
    return redirect('index')
def dashboard(request):
    blog_title="My posts"
    allposts=Post.objects.filter(user=request.user)
    paginator=Paginator(allposts,5)
    page_number=request.GET.get('page')
    page_obj=paginator.get_page(page_number)
    return render(request,"dashboard.html",{"blog_title":blog_title,"page_obj":page_obj})

def newpost(request):
    categories=Category.objects.all()
    form=PostForm()
    if request.method=="POST":
        form=PostForm(request.POST,request.FILES)
        if form.is_valid():
            post=form.save(commit=False)
            post.user=request.user
            post.save()
            return redirect("dashboard")
    return render(request,"newpost.html",{"form":form,"categories":categories})

def edit_post(request,post_id):
    categories=Category.objects.all()
    post=get_object_or_404(Post,id=post_id)
    form=PostForm()
    if request.method=="POST":
        form=PostForm(request.POST,request.FILES,instance=post)
        if form.is_valid():
            form.save()
            messages.success(request,"Post updated successfully")
            return redirect('dashboard')
    return render(request,"editpost.html",{"form":form,"categories":categories,"post":post})

def delete_post(request,post_id):
    post=get_object_or_404(Post,id=post_id)
    post.delete()
    messages.success(request,"Post deleted successfully")
    return redirect('dashboard')

def publish_post(request,post_id):
    post=get_object_or_404(Post,id=post_id)
    post.is_published=True
    post.save()
    messages.success(request,"Post Publish successfully")
    return redirect("dashboard")