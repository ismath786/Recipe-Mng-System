from django.contrib import admin
from users.models import RecipieModel,ReviewModel
# Register your models here.
admin.site.register(RecipieModel)
admin.site.register(ReviewModel)