from django.contrib.auth import get_user_model

from django.db import models


User = get_user_model()


class Category(models.Model):
    """Категория рецепта пользователя."""

    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField()

    def __str__(self):
        return self.title


class Recipe(models.Model):
    """Рецепт пользователя в публикации."""
    author = models.ForeignKey(User,
                               on_delete=models.CASCADE,
                               related_name='recipes')
    text = models.TextField()
    category = models.ForeignKey(Category,
                                 on_delete=models.CASCADE,
                                 related_name='recipes')
    pub_date = models.DateTimeField(auto_now_add=True)
    image = models.ImageField(upload_to='recipes/', blank=True, null=True)

    def __str__(self):
        return self.text


class Comment(models.Model):
    """Комментарий пользователя к рецепту."""
    author = models.ForeignKey(User,
                               on_delete=models.CASCADE,
                               related_name='comments')
    recipe = models.ForeignKey(Recipe,
                               on_delete=models.CASCADE,
                               related_name='comments')
    text = models.TextField()
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.text