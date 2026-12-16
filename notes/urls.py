from django.urls import path
from notes.views import index
from notes import views

from rest_framework.authtoken.views import ObtainAuthToken

from notes.views import SignupView
from notes.views import NotesListView
from notes.views import NotesCreateView
from notes.views import NotesRetrieveUpdateDeleteView




urlpatterns = [

    # html pages

    path("", index, name="index"),
    path("login/",views.user_login,name='user_login'),
    path("add/",views.add_note,name = "add_note"),
    path("update/<int:id>",views.update_note,name = "update_note"),
    path("delete/<int:id>",views.delete_note,name = "delete_note"),
    path('logout/', views.user_logout, name='user_logout'),


    # backend

    path("token/",ObtainAuthToken.as_view()),
    path("register/",SignupView.as_view()),
    path("list/",NotesListView.as_view()),
    path("create/",NotesCreateView.as_view()),
    path("retrieve/<int:pk>/",NotesRetrieveUpdateDeleteView.as_view()),
    path("update/<int:pk>/",NotesRetrieveUpdateDeleteView.as_view()),
    path("delete/<int:pk>/",NotesRetrieveUpdateDeleteView.as_view()),

    
]