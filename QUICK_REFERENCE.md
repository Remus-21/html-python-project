# Quick Reference Guide - Backend API

## Environment Setup
```bash
# Navigate to project
cd c:\Users\User\OneDrive\Desktop\libsys

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Load sample data (optional)
python manage.py populate_sample_data

# Start server
python manage.py runserver

# Run tests
python manage.py test myapp
```

## Model Quick Reference

### BookInventory
```python
from myapp.models import BookInventory

# Create
book = BookInventory.objects.create(
    title="Python 101",
    author="John Doe",
    isbn="1234567890123",
    category="Programming",
    total_copies=5,
    available_copies=5
)

# Read
books = BookInventory.objects.all()
book = BookInventory.objects.get(id=1)

# Update
book.available_copies = 3
book.save()

# Delete
book.delete()

# Check methods
book.is_available()        # Returns: True/False
book.get_issued_count()    # Returns: 2
```

### Member
```python
from myapp.models import Member

# Create
member = Member.objects.create(
    name="Alice Smith",
    email="alice@example.com",
    phone="1234567890",
    address="123 Main St"
)

# Get active members
active = Member.objects.filter(is_active=True)

# Get member's active issues
issues = member.get_active_issues()
```

### IssueReturn
```python
from myapp.models import IssueReturn
from datetime import timedelta

# Create
issue = IssueReturn.objects.create(
    book=book,
    member=member,
    due_date=timezone.now() + timedelta(days=14)
)

# Check if overdue
if issue.is_overdue():
    days = issue.get_days_overdue()

# Mark as returned
issue.return_date = timezone.now()
issue.status = 'Returned'
issue.save()

# Get all overdue
overdue = IssueReturn.objects.filter(
    status='Issued',
    due_date__lt=timezone.now()
)
```

## View Usage

### Homepage
- GET `/` → Display statistics
- Stats: total_books, total_members, active_issues, overdue_books

### Dashboard
- GET `/dashboard/` → System overview
- Shows: recent_issues, overdue_issues, available_books_count

### Books Inventory
- GET `/books/` → List all books (with search)
- POST `/books/` with action=add → Add book
- POST `/books/` with action=update → Update book
- POST `/books/` with action=delete → Delete book

### Members
- GET `/members/` → List all members (with search)
- POST `/members/` with action=add → Add member
- POST `/members/` with action=update → Update member
- POST `/members/` with action=delete → Delete member

### Issue/Return
- GET `/issue-return/` → Show active and returned issues
- POST `/issue-return/` with action=issue → Issue book to member
- POST `/issue-return/` with action=return → Mark book as returned

## Utility Functions

```python
from myapp.utils import *

# Get statistics
stats = get_dashboard_statistics()
member_stats = get_member_statistics(member_id)
book_stats = get_book_statistics(book_id)

# Get issues
overdue = get_overdue_issues()
due_soon = get_due_soon_issues(days=3)

# Calculate
fine = calculate_fine(days_overdue=5)  # Default: 5 per day

# Search
books = search_books("Python")
members = search_members("John")

# Reports
overdue_issues = get_member_overdue_issues(member_id)
report = generate_issue_report()
```

## Forms

```python
from myapp.forms import *

# Book Form
book_form = BookForm(request.POST)
if book_form.is_valid():
    book = book_form.save()

# Member Form
member_form = MemberForm(request.POST)
if member_form.is_valid():
    member = member_form.save()

# Search Forms
search_form = SearchBookForm(request.GET)
search_query = search_form.cleaned_data.get('search')
```

## Admin Features

- Access: http://localhost:8000/admin/
- Login with superuser credentials
- Features:
  - View/Edit books, members, issues
  - Filter by category, status, date
  - Search by title, author, name, email
  - Readonly fields: created_at, updated_at, join_date
  - Custom display methods

## Database Queries

```python
# Count operations
BookInventory.objects.count()
Member.objects.filter(is_active=True).count()

# Filter operations
issued_books = IssueReturn.objects.filter(status='Issued')
overdue = IssueReturn.objects.filter(
    status='Issued',
    due_date__lt=timezone.now()
)

# Related queries
member.issuereturn_set.all()  # All issues for member
book.issuereturn_set.all()    # All issues for book

# Aggregations
from django.db.models import Count
books = BookInventory.objects.annotate(
    total_issues=Count('issuereturn')
)
```

## Signals (Auto-Executed)

Events that trigger automatically:
1. Issue created → Decrease book availability
2. Issue returned → Increase book availability
3. Book saved → Validate available_copies ≤ total_copies
4. Issue deleted → Restore book availability

## Error Handling

All views include:
- Try-except blocks
- User feedback via messages
- Redirect on error
- Status updates

Example:
```python
messages.success(request, 'Book added successfully!')
messages.error(request, 'Error: Book not found')
messages.warning(request, 'Please log in')
```

## Testing

```bash
# Run all tests
python manage.py test myapp

# Run specific test class
python manage.py test myapp.tests.BookInventoryModelTest

# Run with verbosity
python manage.py test myapp -v 2

# Run and show coverage (requires coverage)
coverage run --source='myapp' manage.py test myapp
coverage report
```

## Common Tasks

### Add 5 copies of a book
```python
book = BookInventory.objects.get(id=1)
book.total_copies = 5
book.available_copies = 5
book.save()
```

### Issue a book to member
```python
from datetime import timedelta
book = BookInventory.objects.get(id=1)
member = Member.objects.get(id=1)
issue = IssueReturn.objects.create(
    book=book,
    member=member,
    due_date=timezone.now() + timedelta(days=14)
)
book.available_copies -= 1
book.save()
```

### Return a book
```python
issue = IssueReturn.objects.get(id=1)
issue.return_date = timezone.now()
issue.status = 'Returned'
issue.save()
issue.book.available_copies += 1
issue.book.save()
```

### Get all active issues for a member
```python
member = Member.objects.get(id=1)
active_issues = member.issuereturn_set.filter(status='Issued')
for issue in active_issues:
    print(f"{issue.book.title} due on {issue.due_date}")
```

### Deactivate a member
```python
member = Member.objects.get(id=1)
member.is_active = False
member.save()
```

---

Need help? Check BACKEND_README.md for detailed documentation!
