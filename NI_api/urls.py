from django.urls import path, include
from .views.question_views import (
    QuestionsList,
    QuestionDetail,
)
from .views.answer_views import (
    AnswersList,
    AnswerDetail,
)
from .views.votes_views import VotesView
from .views.chatbot_views import ChatConsumer
from .models import Question, Answer, LikeDislike

urlpatterns = [
    path('questions', QuestionsList.as_view()),
    path('question/<int:pk>/', QuestionDetail.as_view()),
    path('question/<int:pk>/answers', AnswersList.as_view()),
    path('answer/<int:pk>/', AnswerDetail.as_view()),
    path('question/<int:pk>/like', VotesView.as_view(model=Question, vote_type=LikeDislike.LIKE)),
    path('question/<int:pk>/dislike', VotesView.as_view(model=Question, vote_type=LikeDislike.DISLIKE)),
    path('answer/<int:pk>/like', VotesView.as_view(model=Answer, vote_type=LikeDislike.LIKE)),
    path('answer/<int:pk>/dislike', VotesView.as_view(model=Answer, vote_type=LikeDislike.DISLIKE)),
    path('ws/chat/', ChatConsumer.as_asgi()), 
]