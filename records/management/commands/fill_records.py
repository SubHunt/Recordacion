import json
import os
from django.core.management.base import BaseCommand
from django.core.files import File
from records.models import RecordEntry, RecordImage


class Command(BaseCommand):
    help = 'Fill records from prompts/init-data/data.json'

    def handle(self, *args, **options):
        """Create records from JSON data file"""

        # Path to the JSON data file
        json_file_path = os.path.join('prompts', 'init-data', 'data.json')

        try:
            with open(json_file_path, 'r', encoding='utf-8') as file:
                data = json.load(file)
        except FileNotFoundError:
            self.stdout.write(self.style.ERROR(
                f'File not found: {json_file_path}'))
            return
        except json.JSONDecodeError:
            self.stdout.write(self.style.ERROR(
                f'Invalid JSON in file: {json_file_path}'))
            return

        created_count = 0
        skipped_count = 0

        for item in data:
            title = item.get('title')
            description = item.get('description')
            image_preview_path = item.get('image_previe')
            images_paths = item.get('images', [])

            # Check if record with this title already exists
            if RecordEntry.objects.filter(title=title).exists():
                self.stdout.write(self.style.WARNING(
                    f'Record already exists: {title}'))
                skipped_count += 1
                continue

            # Create the record
            record = RecordEntry.objects.create(
                title=title,
                description=description,
                is_approved=True  # Mark as approved since this is initial data
            )

            # Handle preview image
            if image_preview_path and os.path.exists(image_preview_path):
                try:
                    with open(image_preview_path, 'rb') as image_file:
                        record.preview_image.save(
                            os.path.basename(image_preview_path),
                            File(image_file),
                            save=True
                        )
                    self.stdout.write(self.style.SUCCESS(
                        f'Added preview image for: {title}'))
                except Exception as e:
                    self.stdout.write(self.style.ERROR(
                        f'Failed to add preview image for {title}: {str(e)}'))

            # Handle additional images
            for image_path in images_paths:
                if os.path.exists(image_path):
                    try:
                        with open(image_path, 'rb') as image_file:
                            record_image = RecordImage.objects.create(
                                image=File(
                                    image_file, name=os.path.basename(image_path))
                            )
                            record.images.add(record_image)
                        self.stdout.write(self.style.SUCCESS(
                            f'Added image for: {title}'))
                    except Exception as e:
                        self.stdout.write(self.style.ERROR(
                            f'Failed to add image for {title}: {str(e)}'))

            created_count += 1
            self.stdout.write(self.style.SUCCESS(
                f'Created record: {title}'))

        # Summary
        self.stdout.write(self.style.SUCCESS(
            f'\nSummary:'))
        self.stdout.write(self.style.SUCCESS(
            f'Created records: {created_count}'))
        self.stdout.write(self.style.WARNING(
            f'Skipped existing records: {skipped_count}'))
        self.stdout.write(self.style.SUCCESS(
            f'Total records in database: {RecordEntry.objects.count()}'))
