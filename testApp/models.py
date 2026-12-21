from django.db import models
from django.contrib.auth.models import User

class Post(models.Model):
    # 投稿内容
    content = models.TextField()
    # 投稿日時
    created_at = models.DateTimeField(auto_now_add=True)
    # 投稿者
    author = models.ForeignKey(User, on_delete=models.CASCADE)

    # いいね機能
    likes = models.ManyToManyField(
        User, related_name='liked_posts', blank=True
    )

    def __str__(self):
        return f'{self.author.username}: {self.content[:20]}'


class Comment(models.Model):
    post = models.ForeignKey(
        Post, on_delete=models.CASCADE,
        related_name='comments'
    )
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
