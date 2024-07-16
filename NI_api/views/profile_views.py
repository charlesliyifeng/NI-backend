from rest_framework.generics import UpdateAPIView
from rest_framework_simplejwt.authentication import JWTAuthentication
from ..models import Profile
from ..serializers import UserProfileSerializer
from ..permissions import IsOwner

class ProfileUpdate(UpdateAPIView):
    queryset = Profile.objects.all()
    serializer_class = UserProfileSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsOwner]
