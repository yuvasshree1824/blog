from blog.models import Category
from django.core.management.base import BaseCommand
from typing import Any

class Command(BaseCommand):

    def handle(self, *args: Any, **options: Any):

        #Delete existing data
        Category.objects.all().delete()

        categories=['Sports','Technology','Science','Art','Food']

        for category in categories:
            Category.objects.create(name= category)

        self.stdout.write(self.style.SUCCESS("Completed inserting Category data"))