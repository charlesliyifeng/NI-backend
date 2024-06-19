from rest_framework import serializers
from .models import Question, Answer
from djoser.serializers import (UserSerializer as BaseUserSerializer,
                                UserCreateSerializer as BaseUserCreateSerializer)

# User serializers
class UserCreateSerializer(BaseUserCreateSerializer):
    class Meta(BaseUserCreateSerializer.Meta):
        fields = ['id', 'email', 'username', 'password']


class UserSerializer(BaseUserSerializer):
    class Meta(BaseUserSerializer.Meta):
        fields = ['id', 'username']


# Question serializers
class QuestionReadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Question
        fields = ["id", "title", "body", "timestamp", "updated", "user"]
   
    def to_representation(self, instance: Question):
        representation = super().to_representation(instance)
        representation["accepted_answer"] = instance.answers.filter(accepted=True).exists()
        representation["answers_count"] = instance.answers.count()
        representation["user"] = UserSerializer(instance.user).data
        representation["views"] = instance.hit_count.hits
        representation["votes"] = instance.votes.sum_rating()
        # get current vote of request user
        representation["current_user_vote"] = instance.votes.user_vote(self.context["request"].user)
        return representation


class QuestionCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Question
        fields = ["id", "title", "body", "user"]

    def to_internal_value(self, data):
        resource_data = data.copy()
        resource_data["user"] = self.context["request"].user.id
        return super().to_internal_value(resource_data)
    

class QuestionUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Question
        fields = ["id", "title", "body"]


# Answer serializers
class AnswerReadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Answer
        fields = ["id", "body", "accepted", "timestamp", "updated", "user", "question"]

    def to_representation(self, instance: Answer):
        representation = super().to_representation(instance)
        representation["user"] = UserSerializer(instance.user).data
        representation["votes"] = instance.votes.sum_rating()
        # get current vote of request user
        representation["current_user_vote"] = instance.votes.user_vote(self.context["request"].user)
        return representation


class AnswerCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Answer
        fields = ["id", "body", "user", "question"]

    def to_internal_value(self, data):
        resource_data = data.copy()
        resource_data["user"] = self.context["request"].user.id
        resource_data["question"] = self.context["pk"]
        return super().to_internal_value(resource_data)


class AnswerUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Answer
        fields = ["body", "accepted"]