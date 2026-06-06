from django.db import models


class DiagnosticCase(models.Model):
    CATEGORY_CHOICES = [
        ('exc', 'Excavator'),
        ('doz', 'Track-Type Tractor'),
        ('grd', 'Motor Grader'),
        ('gen', 'Electric Power / Gen Set'),
    ]

    machine_model = models.CharField(max_length=100)
    issue_title = models.CharField(max_length=200)
    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES)
    situation = models.TextField()
    task = models.TextField()
    action = models.TextField()
    result = models.TextField()
    result_summary = models.CharField(max_length=300)
    tools_used = models.JSONField(default=list)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return f"{self.machine_model} — {self.issue_title}"


class RebuildSpec(models.Model):
    CATEGORY_CHOICES = [
        ('engines', 'Engine Overhauls'),
        ('trans', 'Powertrain & Transmissions'),
        ('pumps', 'Hydraulic Pumps'),
    ]

    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    title = models.CharField(max_length=150)
    subtitle = models.CharField(max_length=200)
    specs = models.JSONField(default=list)   # list of {"key": ..., "value": ...}
    note = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return f"{self.get_category_display()} — {self.title}"


class CommissioningProject(models.Model):
    label = models.CharField(max_length=100)
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=300)
    stats = models.JSONField(default=list)   # [{"num": "14", "label": "Day window"}, ...]
    phases = models.JSONField(default=list)  # [{"num": 1, "title": ..., "body": ..., "tags": [...]}, ...]
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    company = models.CharField(max_length=150, blank=True)
    email = models.EmailField()
    enquiry_type = models.CharField(max_length=80, blank=True)
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-submitted_at']

    def __str__(self):
        return f"{self.name} <{self.email}> — {self.submitted_at:%Y-%m-%d}"
