"""
Management command to populate database with sample data
Usage: python manage.py populate_sample_data
"""
from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
from myapp.models import BookInventory, Member, IssueReturn


class Command(BaseCommand):
    help = 'Populates the database with sample book, member, and issue data'

    def handle(self, *args, **options):
        # Sample books data
        books_data = [
            {
                'title': 'Python Programming',
                'author': 'Guido van Rossum',
                'isbn': '9780134685991',
                'category': 'Programming',
                'total_copies': 5,
                'available_copies': 3
            },
            {
                'title': 'Django for Beginners',
                'author': 'William Vincent',
                'isbn': '9781695695909',
                'category': 'Web Development',
                'total_copies': 4,
                'available_copies': 2
            },
            {
                'title': 'Clean Code',
                'author': 'Robert C. Martin',
                'isbn': '9780132350884',
                'category': 'Software Engineering',
                'total_copies': 3,
                'available_copies': 1
            },
            {
                'title': 'The Pragmatic Programmer',
                'author': 'David Thomas',
                'isbn': '9780135957059',
                'category': 'Programming',
                'total_copies': 2,
                'available_copies': 0
            },
            {
                'title': 'Design Patterns',
                'author': 'Gang of Four',
                'isbn': '9780201633610',
                'category': 'Software Design',
                'total_copies': 3,
                'available_copies': 2
            },
        ]

        # Sample members data
        members_data = [
            {
                'name': 'John Doe',
                'email': 'john@example.com',
                'phone': '1234567890',
                'address': '123 Main Street'
            },
            {
                'name': 'Jane Smith',
                'email': 'jane@example.com',
                'phone': '9876543210',
                'address': '456 Oak Avenue'
            },
            {
                'name': 'Bob Johnson',
                'email': 'bob@example.com',
                'phone': '5555555555',
                'address': '789 Pine Road'
            },
            {
                'name': 'Alice Brown',
                'email': 'alice@example.com',
                'phone': '4444444444',
                'address': '321 Elm Street'
            },
        ]

        # Create books
        self.stdout.write('Creating sample books...')
        books = []
        for book_data in books_data:
            book, created = BookInventory.objects.get_or_create(
                isbn=book_data['isbn'],
                defaults=book_data
            )
            books.append(book)
            if created:
                self.stdout.write(self.style.SUCCESS(f'  ✓ Created book: {book.title}'))
            else:
                self.stdout.write(f'  - Book already exists: {book.title}')

        # Create members
        self.stdout.write('Creating sample members...')
        members = []
        for member_data in members_data:
            member, created = Member.objects.get_or_create(
                email=member_data['email'],
                defaults=member_data
            )
            members.append(member)
            if created:
                self.stdout.write(self.style.SUCCESS(f'  ✓ Created member: {member.name}'))
            else:
                self.stdout.write(f'  - Member already exists: {member.name}')

        # Create sample issues
        self.stdout.write('Creating sample issues...')
        if len(books) > 0 and len(members) > 0:
            # Issue 1: Current issue
            issue1, created = IssueReturn.objects.get_or_create(
                book=books[0],
                member=members[0],
                issue_date=timezone.now() - timedelta(days=5),
                defaults={
                    'due_date': timezone.now() + timedelta(days=9),
                    'status': 'Issued'
                }
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'  ✓ Created issue: {issue1}'))

            # Issue 2: Overdue issue
            issue2, created = IssueReturn.objects.get_or_create(
                book=books[1],
                member=members[1],
                issue_date=timezone.now() - timedelta(days=20),
                defaults={
                    'due_date': timezone.now() - timedelta(days=5),
                    'status': 'Issued'
                }
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'  ✓ Created issue (OVERDUE): {issue2}'))

            # Issue 3: Returned issue
            issue3, created = IssueReturn.objects.get_or_create(
                book=books[2],
                member=members[2],
                issue_date=timezone.now() - timedelta(days=15),
                defaults={
                    'due_date': timezone.now() - timedelta(days=1),
                    'return_date': timezone.now() - timedelta(days=1),
                    'status': 'Returned'
                }
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'  ✓ Created issue (returned): {issue3}'))

        self.stdout.write(self.style.SUCCESS('\n✓ Sample data population completed successfully!'))
