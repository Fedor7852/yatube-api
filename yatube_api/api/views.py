from django.shortcuts import get_object_or_404
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from posts.models import Comment, Group, Post

from .permissions import IsAuthorOrReadOnly
from .serializers import (
    CommentSerializer,
    GroupSerializer,
    PostSerializer,
)


class PostViewSet(viewsets.ModelViewSet):
    """CRUD для постов; изменять и удалять пост может только автор."""

    queryset = Post.objects.select_related('author', 'group').order_by('pk')
    serializer_class = PostSerializer
    permission_classes = (IsAuthenticated, IsAuthorOrReadOnly)

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class GroupViewSet(viewsets.ReadOnlyModelViewSet):
    """Справочник групп доступен только для чтения."""

    queryset = Group.objects.order_by('pk')
    serializer_class = GroupSerializer
    permission_classes = (IsAuthenticated,)


class CommentViewSet(viewsets.ModelViewSet):
    """CRUD для комментариев, вложенных в конкретный пост."""

    serializer_class = CommentSerializer
    permission_classes = (IsAuthenticated, IsAuthorOrReadOnly)
    lookup_field = 'pk'
    lookup_url_kwarg = 'comment_id'

    def get_post(self):
        return get_object_or_404(Post, pk=self.kwargs['post_id'])

    def get_queryset(self):
        self.get_post()
        return (
            Comment.objects.select_related('author', 'post')
            .filter(post_id=self.kwargs['post_id'])
            .order_by('pk')
        )

    def create(self, request, *args, **kwargs):
        self.get_post()
        return super().create(request, *args, **kwargs)

    def perform_create(self, serializer):
        serializer.save(author=self.request.user, post=self.get_post())
