from django.core.management.base import BaseCommand
from django.contrib.sites.models import Site

class Command(BaseCommand):
    help = 'Setup the Site object for password reset email links'

    def add_arguments(self, parser):
        parser.add_argument(
            '--domain',
            type=str,
            default='localhost:8000',
            help='Domain name for the site (default: localhost:8000)'
        )
        parser.add_argument(
            '--name',
            type=str,
            default='Career AI',
            help='Site name (default: Career AI)'
        )

    def handle(self, *args, **options):
        domain = options['domain']
        name = options['name']
        
        site = Site.objects.get_or_create(id=1)[0]
        site.domain = domain
        site.name = name
        site.save()
        
        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully set Site to:\n'
                f'  Domain: {domain}\n'
                f'  Name: {name}'
            )
        )
