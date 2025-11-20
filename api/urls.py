from django.urls import path
from api.views import *

urlpatterns = [
    path("authors/", AuthorList.as_view(), name="authors"),
    path("authors/<int:pk>/", AuthorDetail.as_view(), name="detail"),
    path("books/", BookList.as_view(), name="books"),
    path("books/<int:pk>/", BookDetail.as_view(), name="detail"),
]