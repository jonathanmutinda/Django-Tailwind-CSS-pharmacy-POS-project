from django.core.management.base import BaseCommand
from categories.models import Category


class Command(BaseCommand):
    help = 'Add default pharmacy categories'

    def handle(self, *args, **kwargs):

        categories = [
            {
                'name': 'Prescription Medicines',
                'description': 'Medicines that require a valid prescription.',
                'domain': 'pharmacy',
            },
            {
                'name': 'Over-the-Counter Medicines',
                'description': 'Medicines available without a prescription.',
                'domain': 'pharmacy',
            },
            {
                'name': 'Antibiotics',
                'description': 'Antibacterial medicines.',
                'domain': 'pharmacy',
            },
            {
                'name': 'Pain Relief',
                'description': 'Medicines used for pain and fever relief.',
                'domain': 'pharmacy',
            },
            {
                'name': 'Vitamins and Supplements',
                'description': 'Vitamins and nutritional supplements.',
                'domain': 'pharmacy',
            },
            {
                'name': 'Medical Equipment',
                'description': 'Medical devices and healthcare equipment.',
                'domain': 'pharmacy',
            },
            {
                'name': 'Personal Care',
                'description': 'Personal hygiene and grooming products.',
                'domain': 'both',
            },
            {
                'name': 'Baby Care',
                'description': 'Baby hygiene and childcare products.',
                'domain': 'both',
            },
            {
                'name': 'First Aid',
                'description': 'First aid and wound care supplies.',
                'domain': 'pharmacy',
            },
            {
                'name': 'Skin Care',
                'description': 'Skincare and dermatological products.',
                'domain': 'both',
            },
        ]

        for item in categories:
            category, created = Category.objects.update_or_create(
                name=item['name'],
                defaults=item
            )

            action = 'Created' if created else 'Updated'
            self.stdout.write(
                self.style.SUCCESS(f'{action}: {category.name}')
            )

        self.stdout.write(
            self.style.SUCCESS('Categories seeded successfully!')
        )