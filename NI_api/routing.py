from django.conf.urls import url
from .chatbot.consumer import ChatConsumer
  
websocket_urlpatterns = [  
    url(r'ws/chat/$', ChatConsumer.as_asgi()),  
]