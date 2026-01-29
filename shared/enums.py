from django.db import models

class ContractType(models.TextChoices):
    CDI = 'CDI', 'Contrat à Durée Indéterminée'
    CDD = 'CDD', 'Contrat à Durée Déterminée'
    FREELANCE = 'FREELANCE', 'Freelance'
    INTERN = 'INTERN', 'Stage'

class PayrollStatus(models.TextChoices):
    DRAFT = 'DRAFT', 'Brouillon'
    VALIDATED = 'VALIDATED', 'Validé'
    PAID = 'PAID', 'Payé'
    ARCHIVED = 'ARCHIVED', 'Archivé'

class DeclarationStatus(models.TextChoices):
    PENDING = 'PENDING', 'En attente'
    SENT = 'SENT', 'Envoyé'
    ACCEPTED = 'ACCEPTED', 'Accepté'
    REJECTED = 'REJECTED', 'Rejeté'
