from django import forms
from django.contrib.auth.models import User
from .models import Member

class MemberCreationForm(forms.ModelForm):
    username = forms.CharField(max_length=150, required=True)
    password = forms.CharField(widget=forms.PasswordInput, required=True)
    email = forms.EmailField(required=True)
    full_name = forms.CharField(max_length=200, required=True)
    contact = forms.CharField(max_length=20, required=False)

    class Meta:
        model = Member
        fields = ['username', 'password', 'full_name', 'email', 'contact']

    def save(self, commit=True):
        # Create the User first
        user = User.objects.create_user(
            username=self.cleaned_data['username'],
            password=self.cleaned_data['password'],
            email=self.cleaned_data['email'],
            first_name=self.cleaned_data['full_name'].split(' ')[0],
            last_name=' '.join(self.cleaned_data['full_name'].split(' ')[1:]) if len(self.cleaned_data['full_name'].split(' ')) > 1 else ''
        )

        # Then create the Member profile
        member = Member.objects.create(
            user=user,
            full_name=self.cleaned_data['full_name'],
            contact=self.cleaned_data['contact'],
            email=self.cleaned_data['email']
        )
        return member