from django.conf import settings
from django.core.files.storage import FileSystemStorage
from cloudinary_storage.storage import MediaCloudinaryStorage


class HybridMediaCloudinaryStorage(MediaCloudinaryStorage):
    """Prefer repository-backed media files; use Cloudinary for new uploads.

    Existing dish images are committed under PROJECT_ROOT/media and must be
    served from the app when present. Images uploaded through Django Admin
    continue to be stored in Cloudinary so they survive Render deployments.
    """

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.local_storage = FileSystemStorage(
            location=settings.MEDIA_ROOT,
            base_url=settings.MEDIA_URL,
        )

    def url(self, name):
        if self.local_storage.exists(name):
            return self.local_storage.url(name)
        return super().url(name)

    def open(self, name, mode="rb"):
        if self.local_storage.exists(name):
            return self.local_storage.open(name, mode)
        return super().open(name, mode)

    def exists(self, name):
        return self.local_storage.exists(name) or super().exists(name)
