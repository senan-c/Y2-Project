from django.http import HttpResponseForbidden
from urllib.parse import urlparse

class RefererCheckMixin:
    def dispatch(self, request, *args, **kwargs):
        referer = request.META.get('HTTP_REFERER')
        if referer:
            referer_host = urlparse(referer).netloc
            if referer_host != request.get_host():
                return HttpResponseForbidden("Access denied: You can only access this page through valid links.")
        else:
            return HttpResponseForbidden("Access denied: Missing referer.")
        return super().dispatch(request, *args, **kwargs)