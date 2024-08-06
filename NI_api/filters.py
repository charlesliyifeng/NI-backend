from django.db.models import Count, Sum
from django.db.models.functions import Coalesce
from rest_framework.filters import BaseFilterBackend

class QuestionFilterBackend(BaseFilterBackend):
    def filter_queryset(self, request, queryset, view):
        filter_by = request.query_params.get('filter', None)
        sort_by = request.query_params.get('sort', None)
        tags = request.query_params.get('tags', None)

        if tags:
            tags = tags.split(',')
            queryset = queryset.filter(tags__name__in=tags).distinct()

        if filter_by == "Accepted":
            queryset = queryset.filter(accepted_answer__isnull=False)
        elif filter_by == "Not Accepted":
            queryset = queryset.exclude(accepted_answer__isnull=False)
        elif filter_by == "No Answer":
            queryset = queryset.filter(answers__isnull=True)
        
        if sort_by == "Votes":
            queryset = queryset.annotate(rating=Coalesce(Sum('votes__vote'), 0)).order_by('-rating')
        elif sort_by == "Views":
            queryset = queryset.order_by('-hit_count_generic__hits')
        elif sort_by == "Newest":
            queryset = queryset.order_by('-timestamp')
        elif sort_by == "Answers":
            queryset = queryset.annotate(answers_count=Count('answers')).order_by('-answers_count')
        
        return queryset
    

class AnswerFilterBackend(BaseFilterBackend):
    def filter_queryset(self, request, queryset, view):
        return queryset.annotate(rating=Coalesce(Sum('votes__vote'), 0)).order_by('-rating')