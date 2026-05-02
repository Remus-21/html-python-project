from django.db import models
from django.utils import timezone
from datetime import timedelta

# Create your models here.
class BookInventory(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    isbn = models.CharField(max_length=13, unique=True)
    category = models.CharField(max_length=100, default='General')
    total_copies = models.PositiveIntegerField(default=1)
    available_copies = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title
    
    def get_issued_count(self):
        return self.total_copies - self.available_copies
    
    def is_available(self):
        return self.available_copies > 0


class Member(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    address = models.TextField(default='')
    join_date = models.DateField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['-join_date']

    def __str__(self):
        return self.name
    
    def get_active_issues(self):
        return self.issuereturn_set.filter(status='Issued')


class IssueReturn(models.Model):
    STATUS_CHOICES = [
        ('Issued', 'Issued'),
        ('Returned', 'Returned'),
        ('Overdue', 'Overdue')
    ]
    
    book = models.ForeignKey(BookInventory, on_delete=models.CASCADE)
    member = models.ForeignKey(Member, on_delete=models.CASCADE)
    issue_date = models.DateTimeField(default=timezone.now)
    due_date = models.DateTimeField()
    return_date = models.DateTimeField(null=True, blank=True)
    status = models.CharField(
        max_length=10, 
        choices=STATUS_CHOICES, 
        default='Issued'
    )

    class Meta:
        ordering = ['-issue_date']

    def __str__(self):
        return f"{self.book.title} - {self.member.name}"
    
    def is_overdue(self):
        if self.status == 'Returned':
            return False
        return timezone.now() > self.due_date
    
    def get_days_overdue(self):
        if self.is_overdue():
            return (timezone.now() - self.due_date).days
        return 0
