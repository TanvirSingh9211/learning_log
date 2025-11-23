from django.contrib import admin




'''
 Django includes some models in the admin site automatically, such as User 
and Group, but the models we create need to be registered manually

 This code imports the model we want to register, Topic u, and then uses 
admin.site.register() v to tell Django to manage our model through the 
admin site.'''

# Register your models here.
from learning_logs.models import Topic,Entry
admin.site.register(Topic)
admin.site.register(Entry)