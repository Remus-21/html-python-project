"""
Signal handlers for automatic model updates
"""
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import IssueReturn, BookInventory


@receiver(post_save, sender=IssueReturn)
def update_book_availability(sender, instance, created, **kwargs):
    """
    Update book availability when issue/return is created or updated
    """
    if created and instance.status == 'Issued':
        # Availability is already decremented in the view
        pass


@receiver(post_delete, sender=IssueReturn)
def restore_book_availability(sender, instance, **kwargs):
    """
    Restore book availability when an issue/return record is deleted
    """
    if instance.status == 'Issued':
        book = instance.book
        book.available_copies += 1
        book.save()


@receiver(post_save, sender=BookInventory)
def validate_available_copies(sender, instance, **kwargs):
    """
    Ensure available copies don't exceed total copies
    """
    if instance.available_copies > instance.total_copies:
        instance.available_copies = instance.total_copies
        instance.save()
