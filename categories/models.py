from django.db import models


class Category(models.Model):

    DOMAIN_CHOICES = [
        ('pharmacy', 'Pharmacy'),
        ('retail', 'Retail'),
        ('both', 'Both'),
    ]

    name = models.CharField(max_length=150)

    code = models.CharField(
        max_length=20,
        unique=True,
        blank=True,
        editable=False
    )

    description = models.TextField(blank=True)

    domain = models.CharField(
        max_length=20,
        choices=DOMAIN_CHOICES,
        default='pharmacy'
    )

    tax_code = models.CharField(
        max_length=20,
        blank=True
    )

    parent = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='subcategories'
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']
        verbose_name_plural = 'Categories'

    def save(self, *args, **kwargs):
        if not self.code:
            super().save(*args, **kwargs)
            self.code = f'CAT{self.pk:04d}'
            return super().save(update_fields=['code'])

        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
