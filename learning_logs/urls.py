from django.urls import path
from . import views

app_name = 'learning_logs'  # this is name space

urlpatterns = [
    path('', views.home, name='home'),     # home page of our first website. 
     path('topics/', views.topics, name='topics'),
     path('topics/<int:topic_id>/',views.topic , name='topic'),
     path('new_topic/', views.new_topic , name='new_topic'),
     path('new_entry/<int:topic_id>/',views.new_entry,name='new_entry')
   
    ]