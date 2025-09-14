from django.contrib import admin
from .models import Post,Category,About

# Register your models here.
class Postadmin(admin.ModelAdmin):
    list_display=['title','content']
    list_filter=['category']
    search_fields=['title','content']

admin.site.register(Post,Postadmin)
admin.site.register(Category)
admin.site.register(About)