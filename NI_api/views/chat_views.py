from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from ..models import Conversation
from ..serializers import ConversationSerializer
from rest_framework_simplejwt.authentication import JWTAuthentication
from ..permissions import IsOwner

class ConversationList(ListCreateAPIView):
    
    serializer_class = ConversationSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsOwner]

    def get_queryset(self):
        return Conversation.objects.filter(user=self.request.user)
    
    def get_serializer_context(self):
        context = super().get_serializer_context()
        context.update({"request": self.request})
        return context
    

class ConversationDetail(RetrieveUpdateDestroyAPIView):
    
    serializer_class = ConversationSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsOwner]
    
    def get_queryset(self):
        return Conversation.objects.filter(user=self.request.user)