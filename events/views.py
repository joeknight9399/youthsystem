from django.shortcuts import render, get_object_or_404, redirect
from .models import Event
from .forms import EventForm

def event_list(request):
    events = Event.objects.all().order_by("date", "time")
    return render(request, "events/list.html", {"events": events})

def event_detail(request, pk):
    event = get_object_or_404(Event, pk=pk)
    return render(request, "events/detail.html", {"event": event})

def event_create(request):
    if request.method == "POST":
        form = EventForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("events:event_list")
    else:
        form = EventForm()
    return render(request, "events/form.html", {"form": form})

def event_update(request, pk):
    event = get_object_or_404(Event, pk=pk)
    if request.method == "POST":
        form = EventForm(request.POST, instance=event)
        if form.is_valid():
            form.save()
            return redirect("events:event_list")
    else:
        form = EventForm(instance=event)
    return render(request, "events/form.html", {"form": form})

def event_delete(request, pk):
    event = get_object_or_404(Event, pk=pk)
    if request.method == "POST":
        event.delete()
        return redirect("events:event_list")
    return render(request, "events/confirm_delete.html", {"event": event})
