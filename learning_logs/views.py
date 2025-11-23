from django.shortcuts import render
from django.http import HttpResponseRedirect
from .models import Topic
from django.urls import reverse
from .forms import TopicForm,EntryForm

# Create your views here.

def home(request):
    return render(request,"learning_logs/home.html")  

def topics(request):
    """Shows all topic"""
    topics = Topic.objects.order_by('date_added')
    context  = {'topics':topics}
    return render(request,'learning_logs/topics.html',context)

def topic(request,topic_id):
    """show entries associated with each topic"""
    topic = Topic.objects.get(id=topic_id)
    entries = topic.entry_set.order_by('-date_added')
    context = {'topic':topic,'entries':entries}
    return render(request,'learning_logs/topic.html',context)

def new_topic(request):
    """Add new topic"""
    if request.method !='POST':
        #creates a blank form for new person
        form = TopicForm()
    else:
        form = TopicForm(request.POST)
        if form.is_valid:
            form.save()
            #redirects the user to topics page
            return HttpResponseRedirect(reverse('learning_logs:topics'))
    
    context = {'form':form}
    return render(request,'learning_logs/new_topic.html',context)
 
def new_entry(request,topic_id):
    """Add new entry"""
    topic = Topic.objects.get(id=topic_id)
    if request.method !='POST':
        form = EntryForm()
    else:
        form = EntryForm(data=request.POST)
        if form.is_valid:
            new_entry = form.save(commit=False)
            new_entry.topic = topic
            new_entry.save()
            return HttpResponseRedirect(reverse('learning_logs:topic',args=[topic_id]))
    
    context = {'form':form,'topic':topic}
    return render(request,'learning_logs/new_entry.html',context)


        
