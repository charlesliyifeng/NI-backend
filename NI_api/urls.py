from django.urls import path, include
from .views.question_views import (
    QuestionsList,
    QuestionDetail,
)
from .views.answer_views import (
    AnswersList,
    AnswerDetail,
)

urlpatterns = [
    path('questions', QuestionsList.as_view()),
    path('question/<int:pk>/', QuestionDetail.as_view()),
    path('question/<int:pk>/answers', AnswersList.as_view()),
    path('answer/<int:pk>/', AnswerDetail.as_view()),
]