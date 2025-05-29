from django.apps import AppConfig


class AtmSystemApiConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'atm_system_api'

    def ready(self):
        import atm_system_api.signals

