from django.urls import reverse 
from django.shortcuts import redirect

class RedirectAuthenticatedUserMiddleware:
    def __init__(self,get_response):
        self.get_response=get_response
    def __call__(self,request):
        if request.user.is_authenticated:
            path_to_redirect= [reverse("login"),reverse("register")]
            if request.path in path_to_redirect:
                return redirect(reverse("index"))
        response=self.get_response(request)
        return response
    
class RedirectUnAuthenticatedUserMiddleware:
    def __init__(self,get_response):
        self.get_response=get_response
    def __call__(self,request):
        if not request.user.is_authenticated:
            path_to_redirect= [reverse("dashboard")]
            if request.path in path_to_redirect:
                return redirect(reverse("index"))
        response=self.get_response(request)
        return response