from django.shortcuts import render

def home_view(request):
    """A simple view that renders the home template."""
    return render(request, 'home.html')
