from django.core.management.base import BaseCommand

from seed_data import run as run_seed


class Command(BaseCommand):
    help = 'Populate initial sample data into the database'

    def handle(self, *args, **options):
        run_seed()
        self.stdout.write(self.style.SUCCESS('Database seeded successfully'))
