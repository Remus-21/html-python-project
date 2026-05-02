# Library Management System - Backend Documentation

## Overview
This is a complete Python/Django backend for a Library Management System. The backend handles:
- Book inventory management
- Member management
- Book issue and return tracking
- Overdue book tracking
- Statistics and reporting

## Project Structure

### Core Files

#### `models.py`
Defines the database models:

- **BookInventory**: Stores book information
  - `title`: Book title
  - `author`: Author name
  - `isbn`: Unique ISBN
  - `category`: Book category
  - `total_copies`: Total number of copies
  - `available_copies`: Currently available copies
  - Methods: `get_issued_count()`, `is_available()`

- **Member**: Stores member information
  - `name`: Member name
  - `email`: Unique email
  - `phone`: Contact number
  - `address`: Member address
  - `join_date`: Automatically set on creation
  - `is_active`: Active status
  - Methods: `get_active_issues()`

- **IssueReturn**: Tracks book issues and returns
  - `book`: ForeignKey to BookInventory
  - `member`: ForeignKey to Member
  - `issue_date`: When book was issued
  - `due_date`: When book is due
  - `return_date`: When book was returned (nullable)
  - `status`: Status (Issued/Returned/Overdue)
  - Methods: `is_overdue()`, `get_days_overdue()`

#### `views.py`
Contains all view functions:

- **index()**: Homepage with system statistics
- **dashboard()**: Overview of system status
- **booksinventory()**: View/manage books (GET/POST)
  - Actions: add, update, delete books
  - Search functionality
- **members()**: View/manage members (GET/POST)
  - Actions: add, update, delete members
  - Search functionality
- **issue_return()**: Manage book issues and returns (GET/POST)
  - Actions: issue books, return books
  - Displays active and overdue issues

#### `forms.py`
Django forms for data validation:
- `BookForm`: Form for creating/updating books
- `MemberForm`: Form for creating/updating members
- `IssueReturnForm`: Form for issuing books
- `SearchBookForm`: Form for searching books
- `SearchMemberForm`: Form for searching members

#### `admin.py`
Django admin configuration:
- Customized admin interfaces for all models
- List displays with relevant fields
- Filtering and search capabilities
- Custom admin methods

#### `urls.py`
URL routing for the application:
- `/` - Home page
- `/dashboard/` - Dashboard
- `/books/` - Books inventory
- `/members/` - Members management
- `/issue-return/` - Issue and return management

#### `utils.py`
Utility functions for common operations:
- `get_dashboard_statistics()`: Get system statistics
- `get_member_statistics(member_id)`: Statistics for a specific member
- `get_book_statistics(book_id)`: Statistics for a specific book
- `get_overdue_issues()`: Get all overdue issues
- `get_due_soon_issues(days)`: Get issues due soon
- `calculate_fine(days_overdue)`: Calculate fine
- `generate_issue_report()`: Generate issue report
- `search_books(query)`: Search books
- `search_members(query)`: Search members

#### `decorators.py`
Custom decorators:
- `@login_required_custom`: Check authentication
- `@handle_exceptions`: Handle view exceptions
- `@json_response`: Return JSON responses

#### `signals.py`
Django signal handlers:
- Auto-update book availability
- Restore availability on deletion
- Validate available copies

#### `apps.py`
App configuration with signal registration

#### `tests.py`
Comprehensive test suite:
- Model tests
- View tests
- Integration tests

### Management Commands

#### `populate_sample_data`
Populates database with sample data
```bash
python manage.py populate_sample_data
```

Creates:
- 5 sample books with various categories
- 4 sample members
- 3 sample issues (current, overdue, returned)

## Setup Instructions

### 1. Install Dependencies
```bash
pip install django
```

### 2. Create Database
```bash
python manage.py migrate
```

### 3. Create Superuser
```bash
python manage.py createsuperuser
```

### 4. Populate Sample Data (Optional)
```bash
python manage.py populate_sample_data
```

### 5. Run Server
```bash
python manage.py runserver
```

## API Usage Examples

### Adding a Book (POST to /books/)
```
Action: add
title: Python Programming
author: Guido van Rossum
isbn: 1234567890123
category: Programming
total_copies: 5
available_copies: 5
```

### Issuing a Book (POST to /issue-return/)
```
Action: issue
book_id: 1
member_id: 1
days_to_issue: 14
```

### Returning a Book (POST to /issue-return/)
```
Action: return
issue_id: 1
```

### Searching Books (GET /books/)
```
?search=Python
```

## Database Relationships

```
BookInventory (1) -------- (Many) IssueReturn
   |
   | [issued_count]
   | [available_copies]

Member (1) -------- (Many) IssueReturn
   |
   | [active_issues]
   | [issued_books]
```

## Statistics Available

### Dashboard Statistics
- Total books
- Total active members
- Active issues
- Overdue books
- Returned books
- Available books

### Member Statistics
- Total issues
- Active issues
- Returned books
- Overdue books

### Book Statistics
- Total issued
- Available copies
- Total copies
- Times issued

## Running Tests
```bash
python manage.py test myapp
```

## Admin Interface
Access Django admin at `/admin/` with your superuser credentials.

Features:
- View all books, members, and issues
- Filter by category, status, date
- Search by title, author, name, email
- Quick actions for common tasks

## Key Features

✓ Complete CRUD operations for books and members
✓ Book issue and return tracking
✓ Automatic overdue detection
✓ Search and filter capabilities
✓ Statistics and reporting
✓ Django admin integration
✓ Signal-based automatic updates
✓ Comprehensive test suite
✓ Management commands for data population
✓ Error handling and validation
✓ Member activity tracking

## Notes

- Book availability is automatically managed when issues/returns are processed
- Overdue books are calculated in real-time
- All timestamps use Django's timezone utilities
- Email addresses and ISBNs are enforced as unique
- Members can be marked as inactive without deletion

---

For more information or questions, refer to Django documentation at https://docs.djangoproject.com/
