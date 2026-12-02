import mimetypes
from django.core.files.base import ContentFile
from django.core.files.storage import Storage
from django.utils.deconstruct import deconstructible


@deconstructible
class DatabaseStorage(Storage):
    """Storage backend that saves and retrieves uploaded files directly from Neon PostgreSQL."""

    def _open(self, name, mode="rb"):
        from core.models import MediaFile
        clean_name = name.replace("\\", "/").lstrip("/")
        try:
            mf = MediaFile.objects.get(name=clean_name)
            return ContentFile(bytes(mf.data), name=clean_name)
        except MediaFile.DoesNotExist:
            raise FileNotFoundError(f"File {clean_name} not found.")

    def _save(self, name, content):
        from core.models import MediaFile
        clean_name = name.replace("\\", "/").lstrip("/")
        if hasattr(content, "read"):
            data = content.read()
        else:
            data = content
        if isinstance(data, str):
            data = data.encode("utf-8")
        else:
            data = bytes(data)

        content_type, _ = mimetypes.guess_type(clean_name)
        content_type = content_type or "image/jpeg"

        MediaFile.objects.update_or_create(
            name=clean_name,
            defaults={"data": data, "content_type": content_type, "size": len(data)},
        )
        return clean_name

    def exists(self, name):
        from core.models import MediaFile
        clean_name = name.replace("\\", "/").lstrip("/")
        return MediaFile.objects.filter(name=clean_name).exists()

    def url(self, name):
        clean_name = name.replace("\\", "/").lstrip("/")
        return f"/media/{clean_name}"

    def size(self, name):
        from core.models import MediaFile
        clean_name = name.replace("\\", "/").lstrip("/")
        try:
            return MediaFile.objects.get(name=clean_name).size
        except MediaFile.DoesNotExist:
            return 0

    def delete(self, name):
        from core.models import MediaFile
        clean_name = name.replace("\\", "/").lstrip("/")
        MediaFile.objects.filter(name=clean_name).delete()
