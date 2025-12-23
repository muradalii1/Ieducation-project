from django.contrib.auth import password_validation
from django.core.exceptions import ValidationError


class AzUserAttributeSimilarityValidator(password_validation.UserAttributeSimilarityValidator):
    def get_help_text(self):
        return "Sifreniz, sexsi melumatlariniza cox oxsar ola bilmez."

    def validate(self, password, user=None):
        try:
            super().validate(password, user)
        except ValidationError:
            raise ValidationError(
                "Sifreniz, sexsi melumatlariniza cox oxsar ola bilmez.",
                code="password_too_similar",
            )


class AzMinimumLengthValidator(password_validation.MinimumLengthValidator):
    def get_help_text(self):
        return f"Sifreniz en az {self.min_length} simvol olmalidir."

    def validate(self, password, user=None):
        try:
            super().validate(password, user)
        except ValidationError:
            raise ValidationError(
                f"Sifreniz en az {self.min_length} simvol olmalidir.",
                code="password_too_short",
            )


class AzCommonPasswordValidator(password_validation.CommonPasswordValidator):
    def get_help_text(self):
        return "Sifreniz cox istifade olunan sifre ola bilmez."

    def validate(self, password, user=None):
        try:
            super().validate(password, user)
        except ValidationError:
            raise ValidationError(
                "Sifreniz cox istifade olunan sifre ola bilmez.",
                code="password_too_common",
            )


class AzNumericPasswordValidator(password_validation.NumericPasswordValidator):
    def get_help_text(self):
        return "Sifreniz yalniz reqemlerden ibaret ola bilmez."

    def validate(self, password, user=None):
        try:
            super().validate(password, user)
        except ValidationError:
            raise ValidationError(
                "Sifreniz yalniz reqemlerden ibaret ola bilmez.",
                code="password_entirely_numeric",
            )
