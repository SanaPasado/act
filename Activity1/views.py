from django.views.generic import ListView

from django.shortcuts import render
from Activity1.forms import RegisterForm, User
from Activity1.models import Tweet

class TweetListView(ListView):
    queryset = Tweet.objects.all()
    template_name = 'TweetListView.html'

def register_page(request):
    form = RegisterForm(request.POST or None)
    context = {'form': form}

    if form.is_valid():
        username = form.cleaned_data.get('username')
        email = form.cleaned_data.get('email')
        password = form.cleaned_data.get('password')
        user = User.objects.create_user(username=username, email=email, password=password)

    return render(request, "register.html", context)
