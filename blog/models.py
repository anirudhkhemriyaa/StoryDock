from django.db import models
from django.contrib.auth.models import User

# Create your models here.



class Tweet(models.Model):
    All='All'
    Technology='Technology'
    Finance='Finance'
    Politics='Politics'
    Sports='Sports'

    
    field=[
        (Technology , 'Technology'),
        (Finance , 'Finance'),
        (Politics , 'Politics'),
        (Sports , 'Sports'),
        (All , 'All')

    ]
    user=models.ForeignKey(User , on_delete=models.CASCADE)
    field=models.CharField(max_length=20 , choices=field  , null=False , default=Finance)
    Heading=models.CharField(max_length=200 ,  blank=True)
    text=models.TextField(max_length=5000)
    photo = models.ImageField(upload_to='photos/' , blank=True , null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now_add=True)
    like = models.ManyToManyField(User , related_name='like_blog' , blank=True)

    def __str__(self):
        return f'{self.user.username} - {self.text[:10]}'
    
    def Number_of_likes(self):
        return self.like.count()