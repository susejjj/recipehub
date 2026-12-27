from rest_framework.routers import DefaultRouter
from .views import CommentViewSet, CategoryViewSet, RecipeViewSet
from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token


router = DefaultRouter()
router.register('categories', CategoryViewSet, basename='categories')
router.register('recipes', RecipeViewSet, basename='recipes')
router.register(r'recipes/(?P<recipe_id>\d+)/comments',
                CommentViewSet,
                basename='comments')

urlpatterns = [
    path('api-token-auth/', obtain_auth_token),
]
urlpatterns += router.urls
