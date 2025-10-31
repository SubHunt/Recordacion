from django.test import TestCase, Client
from django.urls import reverse
from records.models import RecordEntry, RecordImage


class RecordsViewTests(TestCase):
    def setUp(self):
        """Set up test data"""
        self.client = Client()
        self.record = RecordEntry.objects.create(
            title="Test Record",
            description="This is a test record",
            is_approved=True
        )

    def test_home_view(self):
        """Test the home view"""
        response = self.client.get(reverse('records:home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Рекорды")

    def test_create_record_view(self):
        """Test the create record view"""
        response = self.client.get(reverse('records:create_record'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Добавить новый рекорд")

    def test_record_detail_view(self):
        """Test the record detail view"""
        response = self.client.get(
            reverse('records:record_detail', args=[self.record.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.record.title)

    def test_create_record_post(self):
        """Test the create record POST request"""
        response = self.client.post(reverse('records:create_record'), {
            'title': 'New Test Record',
            'description': 'This is a new test record',
        })
        # Should redirect after successful POST
        self.assertEqual(response.status_code, 302)
        # Check that the record was created
        self.assertTrue(RecordEntry.objects.filter(
            title='New Test Record').exists())
