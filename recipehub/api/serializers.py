from rest_framework import serializers
from posts.models import Category, Comment, Recipe


class CategorySerializer(serializers.ModelSerializer):
    """Сериализатор категории."""
    class Meta:
        model = Category
        fields = ('id', 'title', 'slug', 'description')


class RecipeSerializer(serializers.ModelSerializer):
    """Сериализатор рецепта."""
    author = serializers.SlugRelatedField(
        slug_field='username',
        read_only=True
    )

    class Meta:
        model = Recipe
        fields = ('id', 'author', 'text', 'category', 'pub_date', 'image')


class CommentSerializer(serializers.ModelSerializer):
    """Сериализатор комментария."""
    author = serializers.SlugRelatedField(
        slug_field='username',
        read_only=True
    )

    class Meta:
        model = Comment
        fields = ('id', 'author', 'recipe', 'text', 'created')
        read_only_fields = ('recipe',)
