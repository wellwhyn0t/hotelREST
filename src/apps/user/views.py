from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.generics import ListCreateAPIView, UpdateAPIView
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from apps.user.models import User
from apps.user.serializers import UserSerializer


class UserAPIPagination(PageNumberPagination):
    page_size = 3
    page_size_query_param = 'page_size'
    max_page_size = 10


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    # authentication_classes = [JWTAuthentication]
    # permission_classes = [IsAuthenticated]
    pagination_class = UserAPIPagination
    @action('get', detail=True)
    def password(self, request):
        pass


class UserAPIList(ListCreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = (IsAuthenticatedOrReadOnly,)


class UserAPIUpdate(UpdateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer


# class UserAPIView(APIView):
#     # queryset = User.objects.all()
#     # serializer_class = UserSerializer
#     def get(self, request):
#         users = User.objects.all()
#         context = {'info': UserSerializer(users, many=True).data}
#         return Response(context)

#     def post(self, request):
#         serializer = UserSerializer(data=request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         context = {
#             'user': serializer.data,
#         }
#         return Response(context)

#     def put(self, request, *args, **kwargs):
#         pk = kwargs.get('pk')
#         if not pk:
#             return Response({'Error': '1'})
#         self.instance = User.objects.get(pk=pk)
#         serializer = UserSerializer(data=request.data, instance=self.instance)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         context = {
#             'user': serializer.data,
#         }
#         return Response(context)
