from datetime import date

from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Booking, Category, Destination, Profile, Review, TravelGuide


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")


class AdminCustomerCreateForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={"placeholder": "Password (min 6 chars)"}),
        required=True,
        min_length=6,
        help_text="Login password for the traveller"
    )
    phone = forms.CharField(
        max_length=20,
        required=False,
        widget=forms.TextInput(attrs={"placeholder": "e.g. +91 98470 12345"}),
        help_text="Traveller contact number"
    )
    travel_style = forms.ChoiceField(
        choices=Profile.STYLES,
        initial="friends",
        help_text="Preferred travel companionship"
    )
    budget_level = forms.ChoiceField(
        choices=Profile.BUDGETS,
        initial="mid",
        help_text="Estimated budget range"
    )
    interests = forms.CharField(
        max_length=200,
        required=False,
        widget=forms.TextInput(attrs={"placeholder": "e.g. waterfalls, boating, trekking, tea plantations"}),
        help_text="Comma-separated interests"
    )

    class Meta:
        model = User
        fields = ("username", "email", "first_name", "last_name", "password")
        widgets = {
            "username": forms.TextInput(attrs={"placeholder": "Traveller username"}),
            "email": forms.EmailInput(attrs={"placeholder": "traveller@example.com"}),
            "first_name": forms.TextInput(attrs={"placeholder": "First name"}),
            "last_name": forms.TextInput(attrs={"placeholder": "Last name"}),
        }

    def clean_username(self):
        uname = self.cleaned_data["username"].strip()
        if User.objects.filter(username__iexact=uname).exists():
            raise forms.ValidationError("A user with that username already exists.")
        return uname

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])
        user.is_staff = False
        user.is_superuser = False
        if commit:
            user.save()
            profile, _ = Profile.objects.get_or_create(user=user)
            profile.phone = self.cleaned_data.get("phone", "")
            profile.travel_style = self.cleaned_data.get("travel_style", "friends")
            profile.budget_level = self.cleaned_data.get("budget_level", "mid")
            profile.interests = self.cleaned_data.get("interests", "")
            profile.save()
        return user


class TravelGuideForm(forms.ModelForm):
    new_guide_username = forms.CharField(
        required=False,
        label="Or Create New Guide Username",
        help_text="Provide a username to auto-create a login account for this guide"
    )
    new_guide_password = forms.CharField(
        required=False,
        widget=forms.PasswordInput(attrs={"placeholder": "Password (min 6 chars)"}),
        label="New Guide Password",
        help_text="Set a login password for the guide (min 6 characters)"
    )

    class Meta:
        model = TravelGuide
        fields = [
            "name", "phone", "email", "languages", "experience_years",
            "primary_destination", "destinations", "daily_fee", "rating",
            "is_available", "bio", "photo", "user"
        ]
        widgets = {
            "bio": forms.Textarea(attrs={"rows": 3}),
            "destinations": forms.SelectMultiple(attrs={"size": 5}),
        }

    def clean(self):
        cleaned = super().clean()
        new_user = cleaned.get("new_guide_username", "").strip()
        new_pwd = cleaned.get("new_guide_password", "").strip()
        if new_user:
            if len(new_user) < 3:
                self.add_error("new_guide_username", "Username must be at least 3 characters.")
            elif User.objects.filter(username__iexact=new_user).exists():
                self.add_error("new_guide_username", "This username is already taken. Please choose another.")
            if not new_pwd or len(new_pwd) < 6:
                self.add_error("new_guide_password", "Password must be at least 6 characters.")
        return cleaned

    def save(self, commit=True):
        instance = super().save(commit=False)
        new_user = self.cleaned_data.get("new_guide_username", "").strip()
        new_pwd = self.cleaned_data.get("new_guide_password", "").strip()
        if new_user and new_pwd:
            guide_user = User.objects.create_user(
                username=new_user,
                email=instance.email or "",
                password=new_pwd
            )
            instance.user = guide_user
        if commit:
            instance.save()
            self.save_m2m()
        return instance


class DummyPaymentForm(forms.Form):
    PAYMENT_METHODS = [
        ("UPI / QR Code", "UPI / QR Code (Google Pay, PhonePe, Paytm)"),
        ("Credit / Debit Card", "Debit / Credit Card (Visa, MasterCard, RuPay)"),
        ("Net Banking", "Net Banking (SBI, HDFC, ICICI, Federal Bank)"),
    ]
    payment_method = forms.ChoiceField(choices=PAYMENT_METHODS, widget=forms.RadioSelect, initial="UPI / QR Code")
    upi_id = forms.CharField(required=False, max_length=50, widget=forms.TextInput(attrs={"placeholder": "e.g. traveller@okaxis", "class": "input"}))
    card_number = forms.CharField(required=False, max_length=19, widget=forms.TextInput(attrs={"placeholder": "4532 •••• •••• 8892", "class": "input"}))
    card_holder = forms.CharField(required=False, max_length=50, widget=forms.TextInput(attrs={"placeholder": "Name on card", "class": "input"}))
    card_expiry = forms.CharField(required=False, max_length=7, widget=forms.TextInput(attrs={"placeholder": "MM/YY", "class": "input"}))
    card_cvv = forms.CharField(required=False, max_length=4, widget=forms.PasswordInput(attrs={"placeholder": "•••", "class": "input"}))
    bank_name = forms.CharField(required=False, max_length=50, widget=forms.TextInput(attrs={"placeholder": "Bank name", "class": "input"}))


class ChatMessageForm(forms.Form):
    message = forms.CharField(widget=forms.TextInput(attrs={"placeholder": "Type your message here...", "class": "chat-input-field", "autocomplete": "off"}))


class ProfileForm(forms.ModelForm):
    preferred_categories = forms.ModelMultipleChoiceField(
        queryset=Category.objects.all(), required=False, widget=forms.CheckboxSelectMultiple)

    class Meta:
        model = Profile
        fields = ["phone", "preferred_categories", "interests", "budget_level", "travel_style", "passport_expiry"]
        widgets = {"passport_expiry": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d")}


class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ["destination", "package", "hotel", "start_date", "end_date", "travellers", "budget", "notes"]
        widgets = {"start_date": forms.DateInput(attrs={"type": "date"}),
                   "end_date": forms.DateInput(attrs={"type": "date"})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["package"].required = False
        self.fields["hotel"].required = False
        self.fields["travellers"].min_value = 1

    def clean(self):
        data = super().clean()
        s, e, dest = data.get("start_date"), data.get("end_date"), data.get("destination")
        if s and s < date.today():
            self.add_error("start_date", "Choose a date from today onwards.")
        if s and e and e < s:
            self.add_error("end_date", "End date must be after the start date.")
        for key in ("package", "hotel"):
            obj = data.get(key)
            if obj and dest and obj.destination_id != dest.id:
                self.add_error(key, f"This {key} belongs to a different destination.")
        if data.get("travellers") is not None and data["travellers"] < 1:
            self.add_error("travellers", "At least one traveller is required.")
        return data


class PlannerForm(forms.Form):
    destination = forms.ModelChoiceField(queryset=Destination.objects.all())
    days = forms.IntegerField(min_value=1, max_value=14, initial=3)
    travellers = forms.IntegerField(min_value=1, max_value=20, initial=2)
    budget = forms.IntegerField(min_value=0, initial=25000, label="Total budget (₹)")
    start_date = forms.DateField(required=False, widget=forms.DateInput(attrs={"type": "date"}))
    interests = forms.CharField(required=False, max_length=200, help_text="e.g. boating, waterfalls, local food")


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ["rating", "text"]
        widgets = {"rating": forms.NumberInput(attrs={"min": 1, "max": 5}), "text": forms.Textarea(attrs={"rows": 3})}
