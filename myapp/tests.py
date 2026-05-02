from django.test import TestCase, Client
from django.utils import timezone
from datetime import timedelta
from .models import BookInventory, Member, IssueReturn


class BookInventoryModelTest(TestCase):
    """Test cases for BookInventory model"""
    
    def setUp(self):
        self.book = BookInventory.objects.create(
            title='Test Book',
            author='Test Author',
            isbn='1234567890123',
            category='Test',
            total_copies=5,
            available_copies=3
        )

    def test_book_creation(self):
        """Test book creation"""
        self.assertEqual(self.book.title, 'Test Book')
        self.assertEqual(self.book.author, 'Test Author')
        self.assertTrue(self.book.is_available())

    def test_book_str_representation(self):
        """Test string representation of book"""
        self.assertEqual(str(self.book), 'Test Book')

    def test_get_issued_count(self):
        """Test calculation of issued books count"""
        issued_count = self.book.get_issued_count()
        self.assertEqual(issued_count, 2)  # 5 - 3

    def test_is_available(self):
        """Test availability check"""
        self.assertTrue(self.book.is_available())
        self.book.available_copies = 0
        self.assertFalse(self.book.is_available())


class MemberModelTest(TestCase):
    """Test cases for Member model"""
    
    def setUp(self):
        self.member = Member.objects.create(
            name='Test Member',
            email='test@example.com',
            phone='1234567890',
            address='123 Test Street'
        )

    def test_member_creation(self):
        """Test member creation"""
        self.assertEqual(self.member.name, 'Test Member')
        self.assertEqual(self.member.email, 'test@example.com')
        self.assertTrue(self.member.is_active)

    def test_member_str_representation(self):
        """Test string representation of member"""
        self.assertEqual(str(self.member), 'Test Member')

    def test_unique_email(self):
        """Test that email must be unique"""
        with self.assertRaises(Exception):
            Member.objects.create(
                name='Another Member',
                email='test@example.com',
                phone='0987654321'
            )


class IssueReturnModelTest(TestCase):
    """Test cases for IssueReturn model"""
    
    def setUp(self):
        self.book = BookInventory.objects.create(
            title='Test Book',
            author='Test Author',
            isbn='1234567890123',
            total_copies=1,
            available_copies=1
        )
        self.member = Member.objects.create(
            name='Test Member',
            email='test@example.com',
            phone='1234567890'
        )
        self.issue = IssueReturn.objects.create(
            book=self.book,
            member=self.member,
            due_date=timezone.now() + timedelta(days=14)
        )

    def test_issue_creation(self):
        """Test issue creation"""
        self.assertEqual(self.issue.book, self.book)
        self.assertEqual(self.issue.member, self.member)
        self.assertEqual(self.issue.status, 'Issued')

    def test_is_overdue_false(self):
        """Test overdue check when book is not overdue"""
        self.assertFalse(self.issue.is_overdue())

    def test_is_overdue_true(self):
        """Test overdue check when book is overdue"""
        self.issue.due_date = timezone.now() - timedelta(days=1)
        self.issue.save()
        self.assertTrue(self.issue.is_overdue())

    def test_get_days_overdue(self):
        """Test calculation of overdue days"""
        self.issue.due_date = timezone.now() - timedelta(days=5)
        self.issue.save()
        days_overdue = self.issue.get_days_overdue()
        self.assertEqual(days_overdue, 5)

    def test_issue_str_representation(self):
        """Test string representation of issue"""
        expected = f"{self.book.title} - {self.member.name}"
        self.assertEqual(str(self.issue), expected)


class ViewsTest(TestCase):
    """Test cases for views"""
    
    def setUp(self):
        self.client = Client()
        self.book = BookInventory.objects.create(
            title='Test Book',
            author='Test Author',
            isbn='1234567890123',
            total_copies=5,
            available_copies=3
        )
        self.member = Member.objects.create(
            name='Test Member',
            email='test@example.com',
            phone='1234567890'
        )

    def test_index_view(self):
        """Test index view"""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)

    def test_dashboard_view(self):
        """Test dashboard view"""
        response = self.client.get('/dashboard/')
        self.assertEqual(response.status_code, 200)

    def test_books_inventory_view(self):
        """Test books inventory view"""
        response = self.client.get('/books/')
        self.assertEqual(response.status_code, 200)

    def test_members_view(self):
        """Test members view"""
        response = self.client.get('/members/')
        self.assertEqual(response.status_code, 200)

    def test_issue_return_view(self):
        """Test issue return view"""
        response = self.client.get('/issue-return/')
        self.assertEqual(response.status_code, 200)

