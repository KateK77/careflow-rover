"""Private uploads live in PostgreSQL, not Render's ephemeral filesystem."""
from pathlib import PurePosixPath
from uuid import uuid4
from django.core.files.base import ContentFile
from django.core.files.storage import Storage
from django.utils.deconstruct import deconstructible

@deconstructible
class DatabaseStorage(Storage):
    def get_available_name(self, name, max_length=None):
        suffix = PurePosixPath(name).suffix[:16]
        result = 'uploads/' + uuid4().hex + suffix
        if max_length and len(result) > max_length:
            raise ValueError('Upload field max_length is too short')
        return result

    def _save(self, name, content):
        from .models import StoredFile
        StoredFile.objects.create(name=name, content=b''.join(content.chunks()))
        return name

    def _open(self, name, mode='rb'):
        from .models import StoredFile
        if mode not in ('r', 'rb'):
            raise ValueError('Use save() to create an upload')
        try:
            item = StoredFile.objects.get(pk=name)
        except StoredFile.DoesNotExist as exc:
            raise FileNotFoundError(name) from exc
        return ContentFile(bytes(item.content), name=name)

    def exists(self, name):
        from .models import StoredFile
        return StoredFile.objects.filter(pk=name).exists()

    def delete(self, name):
        from .models import StoredFile
        StoredFile.objects.filter(pk=name).delete()

    def size(self, name):
        from .models import StoredFile
        from django.db.models.functions import Length
        return StoredFile.objects.filter(pk=name).annotate(byte_count=Length('content')).values_list('byte_count', flat=True).get()

    def url(self, name):
        raise ValueError('Private uploads require an authorized application download view')
