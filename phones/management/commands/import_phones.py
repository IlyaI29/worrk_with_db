import csv

from django.core.management.base import BaseCommand

from phones.models import Phone


class Command(BaseCommand):
    help = 'Импорт телефонов из phones.csv'

    def add_arguments(self, parser):
        parser.add_argument('--file', default='phones.csv', help='Путь к CSV-файлу')

    def handle(self, *args, **options):
        with open(options['file'], 'r', encoding='utf-8') as file:
            phones = list(csv.DictReader(file, delimiter=';'))

        for phone in phones:
            obj, created = Phone.objects.update_or_create(
                id=int(phone['id']),
                defaults={
                    'name': phone['name'],
                    'image': phone['image'],
                    'price': phone['price'],
                    'release_date': phone['release_date'],
                    'lte_exists': phone['lte_exists'].strip().lower() == 'true',
                },
            )
            if created or not obj.slug:
                obj.save()

        self.stdout.write(self.style.SUCCESS(f'Загружено телефонов: {len(phones)}'))
