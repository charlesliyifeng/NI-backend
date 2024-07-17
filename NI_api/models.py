from django.db import models
from django.contrib.auth.models import AbstractUser
from django.contrib.contenttypes.fields import GenericRelation
from hitcount.models import HitCountMixin, HitCount
from .managers import CustomUserManager, LikeDislikeManager
from django.conf import settings

# Custom user model
class User(AbstractUser):
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']
    username = models.CharField(max_length = 30, unique = False)
    email = models.EmailField(unique = True)

    objects = CustomUserManager()


# User profile
class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete = models.CASCADE)
    bio = models.TextField(max_length = 500, blank = True)
    age = models.PositiveIntegerField(null = True, blank = True)
    gender = models.CharField(max_length = 10, blank = True)
    education = models.CharField(max_length = 50, blank = True)
    hobby = models.CharField(max_length = 50, blank = True)
    profile_picture = models.ImageField(null = True, blank = True)

    def __str__(self):
        return self.user.username + "'s profile"


# Like / Dislike
from django.db import models
from django.contrib.contenttypes.models import ContentType
from django.contrib.contenttypes.fields import GenericForeignKey
 
class LikeDislike(models.Model):
    LIKE = 1
    DISLIKE = -1
 
    VOTES = (
        (DISLIKE, 'Dislike'),
        (LIKE, 'Like')
    )
 
    vote = models.SmallIntegerField(choices=VOTES)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
 
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveIntegerField()
    content_object = GenericForeignKey()
 
    objects = LikeDislikeManager()


# Tag
class Tag(models.Model):
    name = models.CharField(max_length = 50, unique = True)
    description = models.TextField(max_length = 500, blank = True)

    def __str__(self):
        return self.name


# Content related models
class Question(models.Model, HitCountMixin):
    title = models.CharField(max_length = 180)
    body = models.TextField()
    timestamp = models.DateTimeField(auto_now_add = True, auto_now = False, blank = True)
    updated = models.DateTimeField(auto_now = True, blank = True)
    user = models.ForeignKey(User, on_delete = models.SET_NULL, blank = True, null = True)
    tags = models.ManyToManyField(Tag, blank = True)
    
    # views
    hit_count_generic = GenericRelation(
        HitCount, object_id_field='object_pk',
        related_query_name='hit_count_generic_relation'
    )

    # votes
    votes = GenericRelation(LikeDislike, related_query_name='questions')

    def __str__(self):
        return self.title
    

class Answer(models.Model):
    body = models.TextField()
    accepted = models.BooleanField(default = False)
    timestamp = models.DateTimeField(auto_now_add = True, auto_now = False, blank = True)
    updated = models.DateTimeField(auto_now = True, blank = True)
    user = models.ForeignKey(User, on_delete = models.SET_NULL, blank = True, null = True)
    question = models.ForeignKey(Question, 
                                 on_delete = models.CASCADE, 
                                 related_name="answers", 
                                 blank = False, 
                                 null = False)

    # votes
    votes = GenericRelation(LikeDislike, related_query_name='answers')

    def __str__(self):
        return self.body
    

# Chatbot related models
class Conversation(models.Model):
    title = models.CharField(max_length=100)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    
    def __str__(self):
        return f"{self.user}: {self.title}"


class ChatMessage(models.Model):
    id = models.AutoField(primary_key=True)
    conversation = models.ForeignKey(Conversation, default=None, on_delete=models.CASCADE)
    user_response = models.TextField(null=True, default='')
    ai_response = models.TextField(null=True, default='')
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.conversation}: {self.id}"