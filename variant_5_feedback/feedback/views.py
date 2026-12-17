from django.shortcuts import render
from .forms import FeedbackForm

def feedback_view(request):
    if request.method == "POST":
        form = FeedbackForm(request.POST)
        if form.is_valid():
            return render(request, "feedback/accepted.html", {"data": form.cleaned_data})
    else:
        form = FeedbackForm()
    return render(request, "feedback/form.html", {"form": form})
