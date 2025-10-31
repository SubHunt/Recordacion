from django.core.management.base import BaseCommand
from records.models import RecordEntry, RecordImage


class Command(BaseCommand):
    help = 'Add sample records to the database'

    def handle(self, *args, **options):
        """Create sample records for testing"""

        # Create sample records
        records_data = [
            {
                'title': 'Самый высокий человек',
                'description': 'Роберт Уодлоу был самым высоким человеком в истории медицины, его рост составлял 272 см.',
                'is_approved': True
            },
            {
                'title': 'Самое быстрое решение кубика Рубика',
                'description': 'Рекорд по скоростному сборке кубика Рубика составляет 3.47 секунды, установленный Юшэнг Ду.',
                'is_approved': True
            },
            {
                'title': 'Самое долгое удержание дыхания',
                'description': 'Алексей Сегаль продержался под водой 24 минуты 3 секунды, установив мировой рекорд.',
                'is_approved': True
            },
            {
                'title': 'Самый большой бургер',
                'description': 'В США был приготовлен бургер весом 914 кг, который вошел в Книгу рекордов Гиннеса.',
                'is_approved': True
            },
            {
                'title': 'Самый длинный ноготь',
                'description': 'Шридхар Чаттал прорастил ноготь на большом пальце руки длиной 29.1 см.',
                'is_approved': True
            },
            {
                'title': 'Ожидает модерации',
                'description': 'Этот рекорд еще не был одобрен администратором.',
                'is_approved': False
            }
        ]

        for record_data in records_data:
            record, created = RecordEntry.objects.get_or_create(
                title=record_data['title'],
                defaults=record_data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(
                    f'Created record: {record.title}'))
            else:
                self.stdout.write(self.style.WARNING(
                    f'Record already exists: {record.title}'))

        self.stdout.write(self.style.SUCCESS(
            f'\nTotal records in database: {RecordEntry.objects.count()}'))
        self.stdout.write(self.style.SUCCESS(
            f'Approved records: {RecordEntry.objects.filter(is_approved=True).count()}'))
        self.stdout.write(self.style.SUCCESS(
            f'Pending records: {RecordEntry.objects.filter(is_approved=False).count()}'))
