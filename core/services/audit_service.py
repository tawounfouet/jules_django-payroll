from core.models.audit import AuditLog

class AuditService:
    @staticmethod
    def log_action(user, action, instance, details=None, ip_address=None):
        """
        Logs an action performed on a model instance.
        """
        model_name = instance._meta.model_name
        object_id = str(instance.pk)

        AuditLog.objects.create(
            user=user if user and user.is_authenticated else None,
            action=action,
            model_name=model_name,
            object_id=object_id,
            details=details or {},
            ip_address=ip_address
        )
