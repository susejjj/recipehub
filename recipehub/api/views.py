from django.shortcuts import render, get_object_or_404
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from posts.models import Category, Comment, Recipe
from .serializers import CategorySerializer, RecipeSerializer, CommentSerializer
from .permissions import IsAuthorOrReadOnly


class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    """Представление для работы с категорями."""
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class RecipeViewSet(viewsets.ModelViewSet):
    """Представление для работы с рецептами."""
    queryset = Recipe.objects.all()
    serializer_class = RecipeSerializer
    permission_classes = (IsAuthenticated, IsAuthorOrReadOnly)

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class CommentViewSet(viewsets.ModelViewSet):
    """Представление для работы с комментариями."""
    serializer_class = CommentSerializer
    permission_classes = (IsAuthenticated, IsAuthorOrReadOnly)

    def get_recipe(self):
        """Возвращает рецепт по идентификатору или ошибку."""
        return get_object_or_404(Recipe, pk=self.kwargs['recipe_id'])

    def get_queryset(self):
        """Возвращает комментарии указанного рецепта."""
        return Comment.objects.filter(recipe=self.get_recipe())

    def perform_create(self, serializer):
        """Сохраняет в БД комментарий с указанием автора и рецепта."""
        serializer.save(author=self.request.user, recipe=self.get_recipe())