from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class RecipieModel(models.Model):
    recipe_name=models.CharField(max_length=30)
    instructions=models.TextField()
    ingredients=models.CharField(max_length=60)
    mealtype=models.CharField(max_length=30)
    cuisine=models.CharField(max_length=30)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    image=models.ImageField(upload_to="images")

    def __str__(self):
        return self.recipe_name
class ReviewModel(models.Model):
    recipe=models.ForeignKey(RecipieModel,on_delete=models.CASCADE,related_name="recipes")
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rating=models.IntegerField(null=True)
    created = models.DateTimeField(auto_now_add=True)
    comments=models.CharField(null=True)

