from django.core.files.base import ContentFile
from django.test import TestCase
from .storage import DatabaseStorage

class UploadPersistenceTests(TestCase):
    def test_fresh_storage_instance_reads_upload_and_preserves_duplicate_names(self):
        first = DatabaseStorage().save('sample.bin', ContentFile(b'first\x00value'))
        second = DatabaseStorage().save('sample.bin', ContentFile(b'second'))
        self.assertNotEqual(first, second)
        fresh = DatabaseStorage()
        self.assertEqual(fresh.open(first).read(), b'first\x00value')
        self.assertEqual(fresh.size(first), 11)
        self.assertEqual(fresh.open(second).read(), b'second')
        with self.assertRaises(ValueError):
            fresh.url(first)
        fresh.delete(first)
        self.assertFalse(fresh.exists(first))
        self.assertTrue(fresh.exists(second))
        with self.assertRaises(FileNotFoundError):
            fresh.open(first)
