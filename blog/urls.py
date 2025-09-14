from django.urls import path
from . import views


urlpatterns=[
    path('',views.index,name="index"),
    path("post/<str:slug>",views.detail,name="detail"),
    path("about",views.about,name="about"),
    path("contact",views.contact,name="contact"),
    path("register",views.register,name="register"),
    path("login",views.login,name="login"),
    path("logout",views.logout,name="logout"),
    path("dashboard",views.dashboard,name='dashboard'),
    path("newpost",views.newpost,name="newpost"),
    path("editpost/<int:post_id>",views.edit_post,name="editpost"),
    path("deletepost/<int:post_id>",views.delete_post,name="deletepost"),
    path("publish_post/<int:post_id>",views.publish_post,name="publishpost"),
]