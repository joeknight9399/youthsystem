from django.contrib import admin
from .models import Contribution

@admin.register(Contribution)
class ContributionAdmin(admin.ModelAdmin):
    list_display = ("member", "event", "amount", "amount_paid", "balance", "status", "date_contributed")
    search_fields = ("member__full_name", "event__title")
    list_filter = ("status", "date_contributed")
