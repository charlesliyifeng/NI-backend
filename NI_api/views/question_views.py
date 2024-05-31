from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from ..models import Question
from ..serializers import (
    QuestionReadSerializer, 
    QuestionCreateSerializer, 
    QuestionUpdateSerializer,
)
from rest_framework_simplejwt.authentication import JWTAuthentication
from ..permissions import ReadOnly, IsOwner, IsStaff
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from drf_spectacular.utils import extend_schema_view, extend_schema

@extend_schema_view(
    list=extend_schema(summary="List all questions"),
    create=extend_schema(summary="Create a question", request=QuestionCreateSerializer),
)
class QuestionsList(ListCreateAPIView):
    
    queryset = Question.objects.all()
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_serializer_class(self):
        if self.request.method == "POST":
            return QuestionCreateSerializer

        return QuestionReadSerializer
    
    def get_serializer_context(self):
        context = super().get_serializer_context()
        context.update({"request": self.request})
        return context
    

@extend_schema_view(
    retrieve=extend_schema(summary="Retrieve a question"),
    update=extend_schema(summary="Update a question", request=QuestionUpdateSerializer),
    partial_update=extend_schema(summary="Partial update a question", request=QuestionUpdateSerializer),
    destroy=extend_schema(summary="Delete a question"),
)
class QuestionDetail(RetrieveUpdateDestroyAPIView):

    queryset = Question.objects.all()
    authentication_classes = [JWTAuthentication]
    permission_classes = [ReadOnly | IsOwner | IsStaff]
    
    def get_serializer_class(self):
        if self.request.method in ["PUT", "PATCH"]:
            return QuestionUpdateSerializer

        return QuestionReadSerializer