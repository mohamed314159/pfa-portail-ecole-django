from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django.utils.translation import gettext_lazy as _

class EMSILoginForm(AuthenticationForm):
    username = forms.CharField(
        label=_("Matricule"),
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Votre matricule EMSI',
            'autofocus': True
        })
    )
    password = forms.CharField(
        label=_("Mot de passe"),
        strip=False,
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': '••••••••',
            'autocomplete': 'current-password'
        })
    )
    
    error_messages = {
        'invalid_login': _(
            "Matricule ou mot de passe incorrect. Notez que les deux "
            "champs peuvent être sensibles à la casse."
        ),
        'inactive': _("Ce compte est inactif."),
    }