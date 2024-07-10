from rest_framework.generics import ListCreateAPIView, GenericAPIView
from rest_framework.mixins import RetrieveModelMixin, UpdateModelMixin, DestroyModelMixin 
from ..models import Question
from ..serializers import (
    QuestionReadSerializer, 
    QuestionCreateSerializer, 
    QuestionUpdateSerializer,
)
from rest_framework_simplejwt.authentication import JWTAuthentication
from ..permissions import ReadOnly, IsOwner, IsStaff
from ..filters import QuestionFilterBackend
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework import filters
from rest_framework.pagination import PageNumberPagination
from drf_spectacular.utils import extend_schema_view, extend_schema
from hitcount.models import HitCount
from hitcount.views import HitCountMixin

class QuestionsPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 1000

@extend_schema_view(
    list=extend_schema(summary="List all questions"),
    create=extend_schema(summary="Create a question", request=QuestionCreateSerializer),
)
class QuestionsList(ListCreateAPIView):
    
    queryset = Question.objects.order_by('-timestamp')
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [filters.SearchFilter, QuestionFilterBackend]
    search_fields = ['title', '@body']
    pagination_class = QuestionsPagination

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
class QuestionDetail(GenericAPIView, RetrieveModelMixin, UpdateModelMixin, DestroyModelMixin):

    queryset = Question.objects.all()
    authentication_classes = [JWTAuthentication]
    permission_classes = [ReadOnly | IsOwner | IsStaff]
    
    def get_serializer_class(self):
        if self.request.method in ["PUT", "PATCH"]:
            return QuestionUpdateSerializer

        return QuestionReadSerializer

    def get(self, request, *args, **kwargs):
        # increment hit count
        question = Question.objects.get(pk=kwargs["pk"])
        hit_count = HitCount.objects.get_for_object(question)
        hit_count_response = HitCountMixin.hit_count(request, hit_count)
        return self.retrieve(request, *args, **kwargs)

    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)

    def patch(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)