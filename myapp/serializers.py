"""
Serializers and helper classes for API responses
"""
from datetime import datetime
from .models import BookInventory, Member, IssueReturn


class BookSerializer:
    """Serializer for BookInventory model"""
    
    @staticmethod
    def serialize(book):
        """Convert BookInventory instance to dictionary"""
        return {
            'id': book.id,
            'title': book.title,
            'author': book.author,
            'isbn': book.isbn,
            'category': book.category,
            'total_copies': book.total_copies,
            'available_copies': book.available_copies,
            'issued_count': book.get_issued_count(),
            'is_available': book.is_available(),
            'created_at': book.created_at.isoformat(),
            'updated_at': book.updated_at.isoformat(),
        }

    @staticmethod
    def serialize_list(books):
        """Convert list of BookInventory instances to list of dictionaries"""
        return [BookSerializer.serialize(book) for book in books]


class MemberSerializer:
    """Serializer for Member model"""
    
    @staticmethod
    def serialize(member):
        """Convert Member instance to dictionary"""
        return {
            'id': member.id,
            'name': member.name,
            'email': member.email,
            'phone': member.phone,
            'address': member.address,
            'is_active': member.is_active,
            'join_date': member.join_date.isoformat(),
            'active_issues_count': member.get_active_issues().count(),
        }

    @staticmethod
    def serialize_list(members):
        """Convert list of Member instances to list of dictionaries"""
        return [MemberSerializer.serialize(member) for member in members]


class IssueReturnSerializer:
    """Serializer for IssueReturn model"""
    
    @staticmethod
    def serialize(issue):
        """Convert IssueReturn instance to dictionary"""
        return {
            'id': issue.id,
            'book': BookSerializer.serialize(issue.book),
            'member': MemberSerializer.serialize(issue.member),
            'issue_date': issue.issue_date.isoformat(),
            'due_date': issue.due_date.isoformat(),
            'return_date': issue.return_date.isoformat() if issue.return_date else None,
            'status': issue.status,
            'is_overdue': issue.is_overdue(),
            'days_overdue': issue.get_days_overdue(),
        }

    @staticmethod
    def serialize_list(issues):
        """Convert list of IssueReturn instances to list of dictionaries"""
        return [IssueReturnSerializer.serialize(issue) for issue in issues]


class ResponseFormatter:
    """Helper class for formatting API responses"""
    
    @staticmethod
    def success(data, message='Success', status_code=200):
        """Format success response"""
        return {
            'status': 'success',
            'message': message,
            'data': data,
            'status_code': status_code,
        }

    @staticmethod
    def error(message, error_details=None, status_code=400):
        """Format error response"""
        return {
            'status': 'error',
            'message': message,
            'error_details': error_details,
            'status_code': status_code,
        }

    @staticmethod
    def paginated(data, page, total_pages, total_count):
        """Format paginated response"""
        return {
            'status': 'success',
            'data': data,
            'pagination': {
                'current_page': page,
                'total_pages': total_pages,
                'total_count': total_count,
            }
        }


class ValidationHelper:
    """Helper class for data validation"""
    
    @staticmethod
    def validate_book_data(data):
        """Validate book data"""
        errors = []
        
        if not data.get('title') or len(data.get('title', '').strip()) == 0:
            errors.append('Title is required')
        
        if not data.get('author') or len(data.get('author', '').strip()) == 0:
            errors.append('Author is required')
        
        if not data.get('isbn') or len(data.get('isbn', '')) != 13:
            errors.append('ISBN must be 13 characters')
        
        if not isinstance(data.get('total_copies', 0), int) or data.get('total_copies', 0) < 1:
            errors.append('Total copies must be at least 1')
        
        return {'valid': len(errors) == 0, 'errors': errors}

    @staticmethod
    def validate_member_data(data):
        """Validate member data"""
        errors = []
        
        if not data.get('name') or len(data.get('name', '').strip()) == 0:
            errors.append('Name is required')
        
        if not data.get('email') or '@' not in data.get('email', ''):
            errors.append('Valid email is required')
        
        if not data.get('phone') or len(data.get('phone', '')) < 10:
            errors.append('Valid phone number is required')
        
        return {'valid': len(errors) == 0, 'errors': errors}

    @staticmethod
    def validate_issue_data(data):
        """Validate issue data"""
        errors = []
        
        if not data.get('book_id'):
            errors.append('Book ID is required')
        
        if not data.get('member_id'):
            errors.append('Member ID is required')
        
        if not data.get('due_date'):
            errors.append('Due date is required')
        
        return {'valid': len(errors) == 0, 'errors': errors}
