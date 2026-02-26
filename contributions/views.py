from django.shortcuts import render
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
