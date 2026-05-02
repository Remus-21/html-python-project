from django.contrib import admin
from .models import BookInventory, Member, IssueReturn


@admin.register(BookInventory)
class BookInventoryAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'isbn', 'category', 'total_copies', 'available_copies']
    list_filter = ['category', 'created_at']
    search_fields = ['title', 'author', 'isbn']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Book Information', {
            'fields': ('title', 'author', 'isbn', 'category')
        }),
        ('Inventory', {
            'fields': ('total_copies', 'available_copies')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone', 'join_date', 'is_active']
    list_filter = ['is_active', 'join_date']
    search_fields = ['name', 'email', 'phone']
    readonly_fields = ['join_date']
    
    fieldsets = (
        ('Member Information', {
            'fields': ('name', 'email', 'phone', 'address')
        }),
        ('Status', {
            'fields': ('is_active', 'join_date')
        }),
    )


@admin.register(IssueReturn)
class IssueReturnAdmin(admin.ModelAdmin):
    list_display = ['get_book_title', 'get_member_name', 'issue_date', 'due_date', 'status', 'is_overdue_display']
    list_filter = ['status', 'issue_date', 'due_date']
    search_fields = ['book__title', 'member__name']
    readonly_fields = ['issue_date', 'get_days_overdue']
    
    fieldsets = (
        ('Issue Details', {
            'fields': ('book', 'member', 'issue_date')
        }),
        ('Dates', {
            'fields': ('due_date', 'return_date')
        }),
        ('Status', {
            'fields': ('status', 'get_days_overdue')
        }),
    )
    
    def get_book_title(self, obj):
        return obj.book.title
    get_book_title.short_description = 'Book'
    
    def get_member_name(self, obj):
        return obj.member.name
    get_member_name.short_description = 'Member'
    
    def is_overdue_display(self, obj):
        return 'Yes' if obj.is_overdue() else 'No'
    is_overdue_display.short_description = 'Overdue'

