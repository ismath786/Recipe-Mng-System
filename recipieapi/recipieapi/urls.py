"""
URL configuration for recipieapi project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from users import views
from rest_framework.authtoken import views as views1
from django.conf.urls.static import static
from django.conf import settings
from rest_framework.routers import DefaultRouter
router=DefaultRouter()
router.register('recipe',views.RecipeAPIView)
router.register('register',views.UserAPIView)
router.register('addr',views.AddReview)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',include(router.urls)),
    path('search', views.SearchAPIView.as_view()),
    path('login/', views1.obtain_auth_token),
    path('logout/', views.LogoutApiView.as_view()),
    path('allreview/<int:pk>',views.AllReview.as_view()),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)