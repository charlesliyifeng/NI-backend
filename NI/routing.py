import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "NI.settings")

from django.core.asgi import get_asgi_application

asgi_application = get_asgi_application()

from channels.routing import ProtocolTypeRouter, URLRouter
from NI_api.middlewares import WebSocketJWTAuthMiddleware
from NI_api import routing

application = ProtocolTypeRouter(
    {
        "http": asgi_application,
        "websocket": WebSocketJWTAuthMiddleware(URLRouter(routing.websocket_urlpatterns)),
    }
)