from django.urls import path
from .views import *
urlpatterns = [
    path("", home, name="home_url"),
    path('delete_task/<int:id>/',delete_task,name='delete_task'),
    path('update_task/<int:id>/',update_task,name='update_task'),
    # path("update/", views.todoupdate, name='todo_update'),
]
