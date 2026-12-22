from django.apps import AppConfig


class AraAdminConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "ara_admin"
    verbose_name = "Ara Admin"

    def ready(self):
        self._patch_admin_for_jalali()

    def _patch_admin_for_jalali(self):
        from django.contrib.admin.options import BaseModelAdmin
        from django.db import models as M
        from django.utils import timezone
        from django.utils.translation import get_language

        # 1) Global: swap every date/datetime input to our Jalali widget
        #    only when current language is Persian.
        orig = BaseModelAdmin.formfield_for_dbfield

        def patched(self, db_field, request, **kwargs):
            lang = (get_language() or "").lower()
            if lang.startswith("fa"):
                if isinstance(db_field, M.DateTimeField):
                    if "widget" not in kwargs and "form_class" not in kwargs:
                        from ara_admin.forms import JalaliDateTimeField
                        from ara_admin.widgets import JalaliDateTimeInput
                        kwargs["form_class"] = JalaliDateTimeField
                        kwargs["widget"] = JalaliDateTimeInput
                elif isinstance(db_field, M.DateField):
                    if "widget" not in kwargs and "form_class" not in kwargs:
                        from ara_admin.forms import JalaliDateField
                        from ara_admin.widgets import JalaliDateInput
                        kwargs["form_class"] = JalaliDateField
                        kwargs["widget"] = JalaliDateInput
            return orig(self, db_field, request, **kwargs)

        BaseModelAdmin.formfield_for_dbfield = patched

        # 2) UserAdmin: show last_login and date_joined as Jalali (they are readonly).
        try:
            from django.contrib.auth.admin import UserAdmin

            def _fmt(value):
                if not value:
                    return "-"
                if timezone.is_aware(value):
                    value = timezone.localtime(value)
                from ara_admin.jalali import gregorian_to_jalali
                jy, jm, jd = gregorian_to_jalali(value.year, value.month, value.day)
                return f"{jy:04d}/{jm:02d}/{jd:02d} {value.hour:02d}:{value.minute:02d}"

            if not getattr(UserAdmin, "_ara_patched", False):
                UserAdmin._ara_patched = True

                def last_login_jalali(self, obj):
                    return _fmt(obj.last_login)
                last_login_jalali.short_description = "آخرین ورود"
                UserAdmin.last_login_jalali = last_login_jalali

                def date_joined_jalali(self, obj):
                    return _fmt(obj.date_joined)
                date_joined_jalali.short_description = "تاریخ عضویت"
                UserAdmin.date_joined_jalali = date_joined_jalali

                orig_ro = UserAdmin.get_readonly_fields

                def get_readonly_fields(self, request, obj=None):
                    ro = list(orig_ro(self, request, obj))
                    for f in ("last_login", "date_joined"):
                        if f in ro:
                            ro.remove(f)
                    for f in ("last_login_jalali", "date_joined_jalali"):
                        if f not in ro:
                            ro.append(f)
                    return tuple(ro)

                UserAdmin.get_readonly_fields = get_readonly_fields

                orig_fs = UserAdmin.get_fieldsets

                def get_fieldsets(self, request, obj=None):
                    out = []
                    for name, opts in orig_fs(self, request, obj):
                        fields = tuple(
                            "last_login_jalali" if f == "last_login"
                            else "date_joined_jalali" if f == "date_joined"
                            else f
                            for f in opts["fields"]
                        )
                        out.append((name, {**opts, "fields": fields}))
                    return tuple(out)

                UserAdmin.get_fieldsets = get_fieldsets
        except Exception:
            pass