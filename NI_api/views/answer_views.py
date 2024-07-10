from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from ..models import Answer
from ..serializers import (
    AnswerReadSerializer,
    AnswerCreateSerializer,
    AnswerUpdateSerializer,
)
from rest_framework_simplejwt.authentication import JWTAuthentication
from ..permissions import ReadOnly, IsOwner, IsStaff
from ..filters import AnswerFilterBackend
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from drf_spectacular.utils import extend_schema_view, extend_schema

@extend_schema_view(
    list=extend_schema(summary="List all answers"),
    create=extend_schema(summary="Create an answer", request=AnswerCreateSerializer),
)
class AnswersList(ListCreateAPIView):
    
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [AnswerFilterBackend]

    def get_queryset(self):
        return Answer.objects.filter(question_id=self.kwargs["pk"])
    
    def get_serializer_class(self):
        if self.request.method == "POST":
            return AnswerCreateSerializer
        
        return AnswerReadSerializer
    
    def get_serializer_context(self):
        context = super().get_serializer_context()
        context.update({"request": self.request, "pk": self.kwargs["pk"]})
        return context
        

@extend_schema_view(
    retrieve=extend_schema(summary="Retrieve an answer"),
    update=extend_schema(summary="Update an answer", request=AnswerUpdateSerializer),
    partial_update=extend_schema(summary="Partial update an answer", request=AnswerUpdateSerializer),
    destroy=extend_schema(summary="Delete an answer"),
)
class AnswerDetail(RetrieveUpdateDestroyAPIView):

    queryset = Answer.objects.all()
    authentication_classes = [JWTAuthentication]
    permission_classes = [ReadOnly | IsOwner | IsStaff]
    
    def get_serializer_class(self):
        if self.request.method in ["PUT", "PATCH"]:
            return AnswerUpdateSerializer
        
        return AnswerReadSerializer