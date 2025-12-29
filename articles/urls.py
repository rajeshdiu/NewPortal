from django.urls import path
from . import views

urlpatterns = [
    path('', views.ArticleListView.as_view(), name='article_list'),
    path('category/<slug:category_slug>/', views.ArticleListView.as_view(), name='article_list_by_category'),
    path('<slug:article_slug>/', views.ArticleDetailView.as_view(), name='article_detail'),
]
