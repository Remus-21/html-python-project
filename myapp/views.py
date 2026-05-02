from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.contrib import messages
from django.utils import timezone
from datetime import timedelta
from .models import BookInventory, Member, IssueReturn


def index(request):
    """Home page view with system statistics"""
    context = {
        'total_books': BookInventory.objects.count(),
        'total_members': Member.objects.filter(is_active=True).count(),
        'active_issues': IssueReturn.objects.filter(status='Issued').count(),
        'overdue_books': IssueReturn.objects.filter(status='Issued', due_date__lt=timezone.now()).count(),
    }
    return render(request, 'index.html', context)


def dashboard(request):
    """Dashboard with overview and recent activities"""
    recent_issues = IssueReturn.objects.select_related('book', 'member').order_by('-issue_date')[:5]
    overdue_issues = IssueReturn.objects.filter(
        status='Issued', 
        due_date__lt=timezone.now()
    ).select_related('book', 'member')
    
    context = {
        'recent_issues': recent_issues,
        'overdue_issues': overdue_issues,
        'total_available_books': BookInventory.objects.filter(available_copies__gt=0).count(),
        'total_issued': IssueReturn.objects.filter(status='Issued').count(),
        'total_members': Member.objects.count(),
    }
    return render(request, 'dashboard.html', context)


def booksinventory(request):
    """View and manage books inventory"""
    if request.method == 'GET':
        books = BookInventory.objects.all()
        search = request.GET.get('search', '')
        if search:
            books = books.filter(title__icontains=search) | books.filter(author__icontains=search)
        
        context = {
            'books': books,
            'search': search
        }
        return render(request, 'booksinventory.html', context)
    
    elif request.method == 'POST':
        action = request.POST.get('action')
        
        if action == 'add':
            try:
                book = BookInventory.objects.create(
                    title=request.POST.get('title'),
                    author=request.POST.get('author'),
                    isbn=request.POST.get('isbn'),
                    category=request.POST.get('category', 'General'),
                    total_copies=int(request.POST.get('total_copies', 1)),
                    available_copies=int(request.POST.get('available_copies', 1))
                )
                messages.success(request, f'Book "{book.title}" added successfully!')
            except Exception as e:
                messages.error(request, f'Error adding book: {str(e)}')
            return redirect('myapp:booksinventory')
        
        elif action == 'update':
            try:
                book_id = request.POST.get('book_id')
                book = get_object_or_404(BookInventory, id=book_id)
                book.title = request.POST.get('title', book.title)
                book.author = request.POST.get('author', book.author)
                book.category = request.POST.get('category', book.category)
                book.total_copies = int(request.POST.get('total_copies', book.total_copies))
                book.available_copies = int(request.POST.get('available_copies', book.available_copies))
                book.save()
                messages.success(request, f'Book "{book.title}" updated successfully!')
            except Exception as e:
                messages.error(request, f'Error updating book: {str(e)}')
            return redirect('myapp:booksinventory')
        
        elif action == 'delete':
            try:
                book_id = request.POST.get('book_id')
                book = get_object_or_404(BookInventory, id=book_id)
                title = book.title
                book.delete()
                messages.success(request, f'Book "{title}" deleted successfully!')
            except Exception as e:
                messages.error(request, f'Error deleting book: {str(e)}')
            return redirect('myapp:booksinventory')


def members(request):
    """View and manage library members"""
    if request.method == 'GET':
        members_list = Member.objects.all()
        search = request.GET.get('search', '')
        if search:
            members_list = members_list.filter(name__icontains=search) | members_list.filter(email__icontains=search)
        
        context = {
            'members': members_list,
            'search': search
        }
        return render(request, 'members.html', context)
    
    elif request.method == 'POST':
        action = request.POST.get('action')
        
        if action == 'add':
            try:
                member = Member.objects.create(
                    name=request.POST.get('name'),
                    email=request.POST.get('email'),
                    phone=request.POST.get('phone'),
                    address=request.POST.get('address', '')
                )
                messages.success(request, f'Member "{member.name}" added successfully!')
            except Exception as e:
                messages.error(request, f'Error adding member: {str(e)}')
            return redirect('myapp:members')
        
        elif action == 'update':
            try:
                member_id = request.POST.get('member_id')
                member = get_object_or_404(Member, id=member_id)
                member.name = request.POST.get('name', member.name)
                member.phone = request.POST.get('phone', member.phone)
                member.address = request.POST.get('address', member.address)
                member.is_active = request.POST.get('is_active') == 'on'
                member.save()
                messages.success(request, f'Member "{member.name}" updated successfully!')
            except Exception as e:
                messages.error(request, f'Error updating member: {str(e)}')
            return redirect('myapp:members')
        
        elif action == 'delete':
            try:
                member_id = request.POST.get('member_id')
                member = get_object_or_404(Member, id=member_id)
                name = member.name
                member.delete()
                messages.success(request, f'Member "{name}" deleted successfully!')
            except Exception as e:
                messages.error(request, f'Error deleting member: {str(e)}')
            return redirect('myapp:members')


def issue_return(request):
    """Issue books to members and handle returns"""
    if request.method == 'GET':
        active_issues = IssueReturn.objects.filter(status='Issued').select_related('book', 'member')
        returned = IssueReturn.objects.filter(status='Returned').select_related('book', 'member')
        
        context = {
            'active_issues': active_issues,
            'returned_issues': returned,
            'books': BookInventory.objects.filter(available_copies__gt=0),
            'members': Member.objects.filter(is_active=True)
        }
        return render(request, 'issuereturn.html', context)
    
    elif request.method == 'POST':
        action = request.POST.get('action')
        
        if action == 'issue':
            try:
                book_id = request.POST.get('book_id')
                member_id = request.POST.get('member_id')
                
                book = get_object_or_404(BookInventory, id=book_id)
                member = get_object_or_404(Member, id=member_id)
                
                if book.available_copies <= 0:
                    messages.error(request, f'Book "{book.title}" is not available!')
                    return redirect('issue_return')
                
                # Create issue record
                days_to_issue = int(request.POST.get('days_to_issue', 14))
                due_date = timezone.now() + timedelta(days=days_to_issue)
                
                issue = IssueReturn.objects.create(
                    book=book,
                    member=member,
                    due_date=due_date
                )
                
                # Update book availability
                book.available_copies -= 1
                book.save()
                
                messages.success(request, f'Book "{book.title}" issued to "{member.name}"')
            except Exception as e:
                messages.error(request, f'Error issuing book: {str(e)}')
            return redirect('myapp:issue_return')
        
        elif action == 'return':
            try:
                issue_id = request.POST.get('issue_id')
                issue = get_object_or_404(IssueReturn, id=issue_id)
                
                # Update return details
                issue.return_date = timezone.now()
                issue.status = 'Returned'
                issue.save()
                
                # Update book availability
                issue.book.available_copies += 1
                issue.book.save()
                
                messages.success(request, f'Book "{issue.book.title}" returned successfully!')
            except Exception as e:
                messages.error(request, f'Error returning book: {str(e)}')
            return redirect('myapp:issue_return')
