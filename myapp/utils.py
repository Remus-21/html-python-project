"""
Utility functions for the library management system
"""
from django.utils import timezone
from datetime import timedelta
from .models import BookInventory, Member, IssueReturn


def get_dashboard_statistics():
    """Get overall dashboard statistics"""
    stats = {
        'total_books': BookInventory.objects.count(),
        'total_members': Member.objects.filter(is_active=True).count(),
        'active_issues': IssueReturn.objects.filter(status='Issued').count(),
        'overdue_books': IssueReturn.objects.filter(
            status='Issued',
            due_date__lt=timezone.now()
        ).count(),
        'returned_books': IssueReturn.objects.filter(status='Returned').count(),
        'available_books': BookInventory.objects.filter(available_copies__gt=0).count(),
    }
    return stats


def get_member_statistics(member_id):
    """Get statistics for a specific member"""
    try:
        member = Member.objects.get(id=member_id)
        stats = {
            'total_issues': IssueReturn.objects.filter(member=member).count(),
            'active_issues': IssueReturn.objects.filter(member=member, status='Issued').count(),
            'returned_books': IssueReturn.objects.filter(member=member, status='Returned').count(),
            'overdue_books': IssueReturn.objects.filter(
                member=member,
                status='Issued',
                due_date__lt=timezone.now()
            ).count(),
        }
        return stats
    except Member.DoesNotExist:
        return None


def get_book_statistics(book_id):
    """Get statistics for a specific book"""
    try:
        book = BookInventory.objects.get(id=book_id)
        stats = {
            'total_issued': book.get_issued_count(),
            'available': book.available_copies,
            'total_copies': book.total_copies,
            'times_issued': IssueReturn.objects.filter(book=book).count(),
        }
        return stats
    except BookInventory.DoesNotExist:
        return None


def get_overdue_issues():
    """Get all overdue issues"""
    return IssueReturn.objects.filter(
        status='Issued',
        due_date__lt=timezone.now()
    ).select_related('book', 'member').order_by('due_date')


def get_due_soon_issues(days=3):
    """Get issues due within specified days"""
    now = timezone.now()
    future = now + timedelta(days=days)
    return IssueReturn.objects.filter(
        status='Issued',
        due_date__range=[now, future]
    ).select_related('book', 'member').order_by('due_date')


def calculate_fine(days_overdue, fine_per_day=5):
    """Calculate fine for overdue books"""
    if days_overdue <= 0:
        return 0
    return days_overdue * fine_per_day


def get_member_overdue_issues(member_id):
    """Get overdue issues for a specific member"""
    return IssueReturn.objects.filter(
        member_id=member_id,
        status='Issued',
        due_date__lt=timezone.now()
    ).select_related('book').order_by('due_date')


def generate_issue_report():
    """Generate report of all current issues"""
    issues = IssueReturn.objects.filter(status='Issued').select_related('book', 'member')
    report = []
    
    for issue in issues:
        report.append({
            'book_title': issue.book.title,
            'member_name': issue.member.name,
            'issue_date': issue.issue_date,
            'due_date': issue.due_date,
            'is_overdue': issue.is_overdue(),
            'days_overdue': issue.get_days_overdue(),
        })
    
    return report


def search_books(query):
    """Search books by title or author"""
    from django.db.models import Q
    return BookInventory.objects.filter(
        Q(title__icontains=query) |
        Q(author__icontains=query) |
        Q(isbn__icontains=query) |
        Q(category__icontains=query)
    )


def search_members(query):
    """Search members by name or email"""
    from django.db.models import Q
    return Member.objects.filter(
        Q(name__icontains=query) |
        Q(email__icontains=query) |
        Q(phone__icontains=query)
    )
