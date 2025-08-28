from django.http import HttpResponseForbidden
from functools import wraps

# Декоратор для проверки роли на уровне view-функции
def role_required(allowed_roles):
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped_view(request, *args, **kwargs):
            if request.user.is_authenticated:
                # Проверяем, есть ли у пользователя профиль и роль
                if hasattr(request.user, 'profile') and request.user.profile.role:
                    user_role_name = request.user.profile.role.group.name
                    if user_role_name in allowed_roles:
                        return view_func(request, *args, **kwargs)
            # Если проверка не пройдена - возвращаем ошибку 403 (Запрещено)
            return HttpResponseForbidden("Доступ запрещен: недостаточно прав.")
        return _wrapped_view
    return decorator