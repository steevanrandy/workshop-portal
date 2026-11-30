from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator, MinValueValidator
from django.db import models
from django.utils import timezone


class Workshop(models.Model):
    title = models.CharField(max_length=200)
    speaker_name = models.CharField(max_length=150)
    speaker_email = models.EmailField()
    session_date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    venue = models.CharField(max_length=200)
    seat_limit = models.PositiveIntegerField(
        validators=[MinValueValidator(1)]
    )
    description = models.TextField()
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="workshops",
    )

    class Meta:
        ordering = ["session_date", "start_time", "pk"]

    def clean(self):
        super().clean()
        errors = {}

        if self._state.adding and self.session_date:
            if self.session_date < timezone.localdate():
                errors["session_date"] = "Choose today or a future date."

        if self.start_time and self.end_time:
            if self.end_time <= self.start_time:
                errors["end_time"] = "End time must be later than start time."

        if errors:
            raise ValidationError(errors)

    def __str__(self):
        return self.title


def validate_photo_size(photo):
    if photo.size > 2 * 1024 * 1024:
        raise ValidationError("Choose a photo that is 2 MB or smaller.")


class UserProfile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile",
    )
    photo = models.ImageField(
        upload_to="profile_photos/",
        validators=[
            FileExtensionValidator(
                allowed_extensions=["jpg", "jpeg", "png", "webp"]
            ),
            validate_photo_size,
        ],
    )

    def __str__(self):
        return self.user.get_username()