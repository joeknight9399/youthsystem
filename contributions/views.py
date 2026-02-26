from django.shortcuts import render, get_object_or_404, redirect
from .models import Contribution
from .forms import ContributionForm
from django.db.models import Sum, F
from members.models import Member

def contributions_dashboard(request):
    # Members with balances
    members_with_balances = Member.objects.annotate(
        total_amount=Sum("contributions__amount"),
        total_paid=Sum("contributions__amount_paid")
    ).annotate(
        balance=F("total_amount") - F("total_paid")
    ).filter(balance__gt=0)

    # Members with no contributions
    members_without_contributions = Member.objects.filter(contributions__isnull=True)

    context = {
        "members_with_balances": members_with_balances,
        "members_without_contributions": members_without_contributions,
    }
    return render(request, "contributions/dashboard.html", context)

def contribution_list(request):
    contributions = Contribution.objects.select_related("member", "event").all().order_by("-date_contributed")
    return render(request, "contributions/list.html", {"contributions": contributions})

def contribution_detail(request, pk):
    contribution = get_object_or_404(Contribution, pk=pk)
    return render(request, "contributions/detail.html", {"contribution": contribution})

def contribution_create(request):
    if request.method == "POST":
        form = ContributionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("contributions:contribution_list")
    else:
        form = ContributionForm()
    return render(request, "contributions/form.html", {"form": form})

def contribution_update(request, pk):
    contribution = get_object_or_404(Contribution, pk=pk)
    if request.method == "POST":
        form = ContributionForm(request.POST, instance=contribution)
        if form.is_valid():
            form.save()
            return redirect("contributions:contribution_list")
    else:
        form = ContributionForm(instance=contribution)
    return render(request, "contributions/form.html", {"form": form})

def contribution_delete(request, pk):
    contribution = get_object_or_404(Contribution, pk=pk)
    if request.method == "POST":
        contribution.delete()
        return redirect("contributions:contribution_list")
    return render(request, "contributions/confirm_delete.html", {"contribution": contribution})
