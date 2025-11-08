from django.urls import path
from . import views 
from django.contrib.auth import views as auth_views

urlpatterns = [
    # path('admin/', admin.site.urls),
    path('', views.tweet_list , name='tweet_list'),
    path('create', views.tweet_create , name='tweet_create'),
    path('<int:tweet_id>/delete/', views.tweet_delete , name='tweet_delete'),
    path('<int:tweet_id>/edit/', views.tweet_edit , name='tweet_edit'),
    path('register', views.register , name='register'),
    path('login', views.login , name='login'),
    path('my_blogs/<int:profile_id>', views.My_blogs , name='My_blogs'),
    path('logout', views.logout_user, name='logout'),
    path('view_blog/<int:tweet_id>', views.view_blog, name='view_blog'),
    path('tweet_like/<int:tweet_id>', views.like, name='like'),
]