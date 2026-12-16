from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from rest_framework import authentication,permissions
from rest_framework.generics import ListAPIView,CreateAPIView,RetrieveAPIView,UpdateAPIView,DestroyAPIView

from notes.models import Notes
from notes.serializers import UserSerializer,NotesSerializer

# Create your views here.

def index(request):

    notes = Notes.objects.all()

    return render(request, 'index.html', {'notes': notes})


def user_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('index')
        else:
            return render(request, 'index.html', {
                'error': 'Invalid username or password'
            })

    return redirect('index')

def add_note(request):
    if request.method == "POST":
        try:
            title = request.POST.get('title')
            description = request.POST.get('description')

            if not title or not description:
                messages.error(request, "All fields are required.")
                return redirect('index')

            Notes.objects.create(
                title=title,
                description=description
            )

            messages.success(request, "Note added successfully!")
            return redirect('index')

        except Exception as e:
            messages.error(request, "Something went wrong.")
            return redirect('index')

    return redirect('index')


def update_note(request,id):
    
    try:
        note = Notes.objects.get(id=id)

        if request.method == "POST":
            title = request.POST.get('title')
            description = request.POST.get('description')

            if not title or not description:
                messages.error(request,"All fields are required.")
                return redirect('index')

            note.title = title
            note.description = description
            note.save()

            messages.success(request, "Note updated successfully!")
            return redirect('index')

        return redirect('index')

    except Notes.DoesNotExist:
        messages.error(request, "Note not found.")
        return redirect('index')

    except Exception as e:
        messages.error(request, "Something went wrong.")
        return redirect('index')


def delete_note(request, id):
    try:
        note = Notes.objects.get(id=id)
        note.delete()

        messages.success(request, "Note deleted successfully!")

    except Notes.DoesNotExist:
        messages.error(request, "Note not found.")

    except Exception:
        messages.error(request, "Error deleting note.")

    return redirect('index')


def user_logout(request):
    logout(request)
    return redirect('index')


class SignupView(APIView):

    def post(self,request):

        form_data = request.data 

        serializer_instance = UserSerializer(data = form_data)

        if serializer_instance.is_valid():

            cleaned_data = serializer_instance.validated_data

            instance = User.objects.create_user(**cleaned_data)

            serializer_instance = UserSerializer(instance)

            return Response(data = serializer_instance.data)
        else:
            return Response(data = serializer_instance.errors)
        

class NotesListView(ListAPIView):

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    serializer_class = NotesSerializer
    queryset = Notes.objects.all()

class NotesCreateView(CreateAPIView): 

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    serializer_class = NotesSerializer
    queryset = Notes.objects.all()

class NotesRetrieveUpdateDeleteView(RetrieveAPIView,UpdateAPIView,DestroyAPIView):

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    serializer_class = NotesSerializer   
    queryset = Notes.objects.all()










