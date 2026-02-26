from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.models import User

from contributions.models import Contribution
from attendance.models import Attendance
from roles.models import Role
from events.models import Event
from .models import Member
from .forms import MemberForm, UserForm


# Member dashboard for logged-in users
@login_required(login_url="/users/member-login/")
def member_dashboard(request):
    member = request.user.member  # OneToOneField with User

    contributions = Contribution.objects.filter(member=member)
    attendance = Attendance.objects.filter(member=member).select_related("member")
    roles = Role.objects.filter(member=member).select_related("member")
    events = Event.objects.all().order_by("date")[:5]

    context = {
        "member": member,
        "contributions": contributions,
        "attendance": attendance,
        "roles": roles,
        "events": events,
    }
    return render(request, "members/member_dashboard.html", context)


# CRUD views for Member
def member_list(request):
    members = Member.objects.all()
    return render(request, "members/list.html", {"members": members})

def member_detail(request, pk):
    member = get_object_or_404(Member, pk=pk)
    return render(request, "members/detail.html", {"member": member})

def member_create(request):
    if request.method == "POST":
        form = MemberForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("member_list")
    else:
        form = MemberForm()
    return render(request, "members/form.html", {"form": form})

def member_update(request, pk):
    member = get_object_or_404(Member, pk=pk)
    if request.method == "POST":
        form = MemberForm(request.POST, instance=member)
        if form.is_valid():
            form.save()
            return redirect("member_list")
    else:
        form = MemberForm(instance=member)
    return render(request, "members/form.html", {"form": form})


# Create a User account only
def user_create(request):
    if request.method == "POST":
        form = UserForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data["password"])  # hash password
            user.save()
            return redirect("member_create")  # after creating user, go to member form
    else:
        form = UserForm()
    return render(request, "members/user_form.html", {"form": form})


# Create both User + Member in one step
def user_member_create(request):
    if request.method == "POST":
        user_form = UserForm(request.POST)
        member_form = MemberForm(request.POST)

        if user_form.is_valid() and member_form.is_valid():
            # Save User first
            user = user_form.save(commit=False)
            user.set_password(user_form.cleaned_data["password"])
            user.save()

            # Save Member and link to User
            member = member_form.save(commit=False)
            member.user_link = user
            member.save()

            return redirect("member_list")
    else:
        user_form = UserForm()
        member_form = MemberForm()

    return render(request, "members/user_member_form.html", {
        "user_form": user_form,
        "member_form": member_form,
    })
    
def member_delete(request, pk):
    member = get_object_or_404(Member, pk=pk)
    if request.method == "POST":
        member.delete()
        return redirect("member_list")
    return render(request, "members/member_confirm_delete.html", {"member": member})
