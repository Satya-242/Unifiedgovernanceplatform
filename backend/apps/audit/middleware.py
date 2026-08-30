from django.utils.deprecation import MiddlewareMixin

from .models import AuditLog


class AuditMiddleware(MiddlewareMixin):
    def process_response(self, request, response):
        if not hasattr(request, "user") or not request.user.is_authenticated:
            return response

        try:
            actor_email = getattr(request.user, "email", "") or getattr(
                request.user, "username", ""
            )
            actor_role = getattr(request.user, "role", "") or ""
            municipality = getattr(request.user, "municipality", None)

            x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")
            if x_forwarded_for:
                ip_address = x_forwarded_for.split(",")[0].strip()
            else:
                ip_address = request.META.get("REMOTE_ADDR", "")

            user_agent = request.META.get("HTTP_USER_AGENT", "")

            AuditLog.objects.create(
                actor=request.user,
                actor_email=actor_email,
                actor_role=actor_role,
                action=request.method,
                target_type=request.path,
                target_id="",
                municipality=municipality,
                ip_address=ip_address,
                user_agent=user_agent,
                data={
                    "path": request.path,
                    "method": request.method,
                    "status_code": response.status_code,
                    "query_params": dict(request.GET),
                },
            )
        except Exception:
            pass

        return response
