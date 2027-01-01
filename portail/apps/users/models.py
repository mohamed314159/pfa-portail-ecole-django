from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _

class User(AbstractUser):
    class Role(models.TextChoices):
        STUDENT = 'student', _('Étudiant')
        PROFESSOR = 'professor', _('Professeur')
        ADMIN = 'admin', _('Administrateur')
        STAFF = 'staff', _('Personnel administratif')
    
    # Supprime le champ username par défaut
    username = None
    # Ajoute le champ matricule comme identifiant unique
    matricule = models.CharField(_('matricule'), max_length=20, unique=True)
    role = models.CharField(_('rôle'), max_length=20, choices=Role.choices)
    phone = models.CharField(_('téléphone'), max_length=15, blank=True)
    
    # Définit matricule comme champ d'authentification
    USERNAME_FIELD = 'matricule'
    REQUIRED_FIELDS = ['email', 'first_name', 'last_name']
    
    def __str__(self):
        return f"{self.matricule} - {self.get_full_name()}"

class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student_profile')
    year = models.PositiveSmallIntegerField(_('année'), choices=[(i, f"Année {i}") for i in range(1, 6)])
    group = models.CharField(_('groupe'), max_length=2)  # Ex: G1, G2
    subgroup = models.CharField(_('sous-groupe'), max_length=3)  # Ex: G11, G12
    
    class Meta:
        verbose_name = _('profil étudiant')
        verbose_name_plural = _('profils étudiants')
    
    def __str__(self):
        return f"{self.user} - G{self.group}{self.subgroup}"