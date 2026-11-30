from django import forms
from django.utils import timezone

from .models import UserProfile, Workshop


class WorkshopForm(forms.ModelForm):
    class Meta:
        model = Workshop
        fields = [
            "title",
            "speaker_name",
            "speaker_email",
            "session_date",
            "start_time",
            "end_time",
            "venue",
            "seat_limit",
            "description",
        ]
        widgets = {
            "session_date": forms.DateInput(
                format="%Y-%m-%d", attrs={"type": "date"}
            ),
            "start_time": forms.TimeInput(
                format="%H:%M", attrs={"type": "time"}
            ),
            "end_time": forms.TimeInput(
                format="%H:%M", attrs={"type": "time"}
            ),
            "seat_limit": forms.NumberInput(attrs={"min": 1}),
            "description": forms.Textarea(attrs={"rows": 4}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance.pk is None:
            self.fields["session_date"].widget.attrs["min"] = (
                timezone.localdate().isoformat()
            )


class ProfilePhotoForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ["photo"]
        labels = {"photo": "Profile photo"}
        help_texts = {"photo": "Choose a JPG, JPEG, PNG, or WEBP image up to 2 MB."}
        widgets = {
            "photo": forms.FileInput(
                attrs={"accept": ".jpg,.jpeg,.png,.webp"}
            ),
        }

    def clean_photo(self):
        photo = self.cleaned_data["photo"]
        image = getattr(photo, "image", None)

        if image is not None and image.format not in {"JPEG", "PNG", "WEBP"}:
            raise forms.ValidationError("Choose a JPG, PNG, or WEBP image.")

        return photo