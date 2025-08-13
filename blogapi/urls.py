from django.urls import path
from .views import PostListCreateView, PostRetrieveUpdateDestroyView, UserRegistrationView

urlpatterns = [
    path('posts/', PostListCreateView.as_view(), name='post-list-create'),
    path('posts/<int:pk>/', PostRetrieveUpdateDestroyView.as_view(), name='post-detail'),
    path('register/', UserRegistrationView.as_view(), name='user-register'),

]
