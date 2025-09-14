from blog.models import Post,Category
from django.core.management.base import BaseCommand
from typing import Any
import random

class Command(BaseCommand):
    def handle(self, *args: Any, **options: Any):

        #Delete existing data
        Post.objects.all().delete()



        titles=[
            'The Honest Woodcutter',
            'The Lion and the Mouse',
            'The Boy Who Cried Wolf',
            'The Golden Goose',
            'The Ant and the Grasshopper',
            'The Fox and the Grapes',
            'The Tortoise and the Hare',
            'The Thirsty Crow',
            'The Clever Monkey',
            'The Farmer and His Sons',
        ]
        
        contents = [
            "A woodcutter loses his axe in the river. A spirit offers him gold and silver axes, but he chooses honesty by taking only his own. Honesty is always rewarded.",
            "A small mouse helps a mighty lion escape from a hunter’s net. Even the smallest creature can be of great help.",
            "A shepherd boy lied about a wolf many times. When a real wolf came, no one believed him. Always speak the truth.",
            "A poor farmer finds a goose that lays golden eggs. Greed makes him kill it, losing everything. Greed destroys happiness.",
            "The ant works hard storing food for winter, while the grasshopper wastes time. When winter arrives, only the ant survives comfortably. Hard work pays off.",
            "A fox tries to eat grapes but cannot reach them. He walks away saying they are sour. People often pretend to dislike what they cannot have.",
            "A hare mocks a slow tortoise but loses the race due to overconfidence. Slow and steady wins the race.",
            "A crow drops stones into a pitcher to raise the water level and drink. Where there is a will, there is a way.",
            "A crocodile tries to trick a monkey, but the monkey outsmarts him. Intelligence is stronger than brute force.",
            "A farmer teaches his sons unity by asking them to break sticks together. United, they cannot be broken. Unity is strength."
        ]

        img_urls=[
            "https://lipsum.app/id/1/340x340",
            "https://lipsum.app/id/2/340x340",
            "https://lipsum.app/id/3/340x340",
            "https://lipsum.app/id/4/340x340",
            "https://lipsum.app/id/5/340x340",
            "https://lipsum.app/id/6/340x340",
            "https://lipsum.app/id/7/340x340",
            "https://lipsum.app/id/8/340x340",
            "https://lipsum.app/id/9/340x340",
            "https://lipsum.app/id/10/340x340"

        ]

        categories=Category.objects.all()

        for title,content,img_url in zip(titles,contents,img_urls):
            category=random.choice(categories)
            Post.objects.create(title=title,content=content,img_url=img_url,category=category)

        self.stdout.write(self.style.SUCCESS("Completed inserting data"))