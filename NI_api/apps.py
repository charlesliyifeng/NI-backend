from django.apps import AppConfig

class NiApiConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'NI_api'
    def ready(self):
        import NI_api.signals
