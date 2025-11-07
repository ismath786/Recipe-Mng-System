from django.http import Http404
from django.shortcuts import render

# Create your views here.
from users.models import RecipieModel,ReviewModel
from users.serializers import RecipeSerializer,UserSerializer,ReviewSerializer
from django.contrib.auth.models import User

from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
class RecipeAPIView(viewsets.ModelViewSet):
    queryset = RecipieModel.objects.all()
    serializer_class = RecipeSerializer
class UserAPIView(viewsets.ModelViewSet):
    queryset=User.objects.all()
    serializer_class = UserSerializer
from rest_framework.views import APIView
from django.db.models import Q
from rest_framework import status
class SearchAPIView(APIView):

    def get(self,request):
        query=self.request.query_params.get('search')
        if query:
            r=RecipieModel.objects.filter(Q(recipe_name__icontains=query)|Q(mealtype__icontains=query)|Q(cuisine__icontains=query))
            if not r.exists():
                return Response({'msg': "no results found"}, status=status.HTTP_200_OK)
            recipes=RecipeSerializer(r,many=True,context={'request':request})
            return Response(recipes.data,status=status.HTTP_200_OK)
        else:
            return Response({'msg':"no results found"},status=status.HTTP_200_OK)
class LogoutApiView(APIView):
    permission_classes = [IsAuthenticated,]
    def get(self,request):
        self.request.user.auth_token.delete()
        return Response({'msg':'logout successfully'},status=status.HTTP_200_OK)
class AddReview(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    queryset = ReviewModel.objects.all()
    serializer_class = ReviewSerializer
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
class AllReview(APIView):
    def get_object(self,pk):
        try:
            return RecipieModel.objects.get(id=pk)
        except:
            raise Http404
    def get(self,request,pk):
        s=self.get_object(pk)
        r=ReviewModel.objects.filter(recipe=s)
        rev=ReviewSerializer(r,many=True)
        return Response(rev.data,status=status.HTTP_200_OK)
