from django.db import models


''' We’ve created a class called Topic, which inherits from Model—a parent 
class included in Django that defines the basic functionality of a model. 
Only two attributes are in the Topic class: text and date_added. 
The text attribute is a CharField—a piece of data that’s made up of 
characters, or text u. You use CharField when you want to store a small 
amount of text, such as a name, a title, or a city. When we define a CharField 
attribute, we have to tell Django how much space it should reserve in the 
database. Here we give it a max_length of 200 characters, which should be 
enough to hold most topic names.
 The date_added attribute is a DateTimeField—a piece of data that will 
record a date and time v. We pass the argument auto_add_now=True, which 
tells Django to automatically set this attribute to the current date and time 
whenever the user creates a new topic

To see the different kinds of fields you can use in a model, see the Django Model 
Field Reference at https://docs.djangoproject.com/en/1.8/ref/models/fields/

 Django calls a __str__() method to display 
a simple representation of a model. Here we’ve written a __str__() method 
that returns the string stored in the text attribute w.'''

class Topic(models.Model):
    """A model so that user can add topics of their daily loging"""

    text = models.CharField(max_length=200)
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        '''a function that return string of topic on website'''
        return self.text
    



''' The Entry class inherits from Django’s base Model class, just as Topic 
did u. The first attribute, topic, is a ForeignKey instance v. A foreign key is a 
database term; it’s a reference to another record in the database. This is the 
code that connects each entry to a specific topic. Each topic is assigned a 
key, or ID, when it’s created. When Django needs to establish a connection 
between two pieces of data, it uses the key associated with each piece of 
information. We’ll use these connections shortly to retrieve all the entries 
associated with a certain topic.
 Next is an attribute called text, which is an instance of TextField w. 
This kind of field doesn’t need a size limit, because we don’t want to limit 
the size of individual entries. The date_added attribute allows us to present 
entries in the order they were created and to place a timestamp next to 
each entry.
 At x we nest the Meta class inside our Entry class. Meta holds extra infor
mation for managing a model; here it allows us to set a special attribute 
telling Django to use Entries when it needs to refer to more than one entry.
(Without this, Django would refer to multiple entries as Entrys.) Finally, 
the __str__() method tells Django which information to show when it refers 
to individual entries. Because an entry can be a long body of text, we tell 
Django to show just the first 50 characters of text y. We also add an ellipsis 
to clarify that we’re not always displaying the entire entry'''

class Entry(models.Model):
    """something special about a topic """
    topic = models.ForeignKey(Topic,on_delete=models.CASCADE)  # not given in book ,this second argument teells django what to do with entries when a
    text = models.CharField()                                  #topic is deleted so that it doesn,t cause database error here models.CASCADE TELL django to delete all entries also like a waterfall. 
    date_added = models.DateTimeField(auto_now_add=True)

    
    class Meta:
        verbose_name_plural = 'entries'

    def __str__(self):
        """string representation of model"""
        return self.text[:50]+'...'    
