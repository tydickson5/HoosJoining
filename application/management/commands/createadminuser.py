from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from application.models import UserAdministrators
from django.db import IntegrityError
import getpass

class Command(BaseCommand):
    help = 'Creates a Django User AND a standalone UserAdministrators record'

    def add_arguments(self, parser):
        parser.add_argument('username', type=str, help='Username for the new admin')
        parser.add_argument('code', type=str, help='10-character admin code')

    def handle(self, *args, **options):
        username = options['username']
        admin_code = options['code']

        if len(admin_code) > 10:
            self.stdout.write(self.style.ERROR('Error: Code must be 10 chars or less.'))
            return

        # 1. Create the actual Django User (for login/authentication)
        user, created = User.objects.get_or_create(username=username)
        
        if created:
            self.stdout.write(self.style.WARNING(f'New User detected. Setting password for {username}...'))
            password = getpass.getpass("Enter Password: ")
            user.set_password(password)
            user.save()
            self.stdout.write(self.style.SUCCESS(f'Django User "{username}" created.'))
        else:
            self.stdout.write(self.style.WARNING(f'Django User "{username}" already exists. Proceeding to Admin record.'))

        # 2. Create the standalone UserAdministrators record
        try:
            admin_obj, admin_created = UserAdministrators.objects.update_or_create(
                username=username,
                defaults={'code': admin_code}
            )

            if admin_created:
                self.stdout.write(self.style.SUCCESS(f'SUCCESS: Standalone Admin record created for "{username}" with code "{admin_code}".'))
            else:
                self.stdout.write(self.style.WARNING(f'UPDATED: Admin code for "{username}" updated to "{admin_code}".'))

        except IntegrityError:
            self.stdout.write(self.style.ERROR(f'FAILED: The code "{admin_code}" is already in use by another admin.'))