from datetime import date, datetime

from django.forms.widgets import TextInput

from .jalali import format_jalali


class JalaliDateInput(TextInput):
    input_type = "text"

    class Media:
        js = ("ara_admin/js/jalali-datepicker.js",)
        css = {"all": ("ara_admin/css/jalali-datepicker.css",)}

    def __init__(self, attrs=None):
        defaults = {
            "data-ara-jalali": "date",
            "autocomplete": "off",
            "placeholder": "1403/09/15",
            "inputmode": "numeric",
            "dir": "ltr",
        }
        if attrs:
            defaults.update(attrs)
        super().__init__(defaults)

    def format_value(self, value):
        if not value:
            return ""
        if isinstance(value, (date, datetime)):
            return format_jalali(value, include_time=False)
        return str(value)


class JalaliDateTimeInput(TextInput):
    input_type = "text"

    class Media:
        js = ("ara_admin/js/jalali-datepicker.js",)
        css = {"all": ("ara_admin/css/jalali-datepicker.css",)}

    def __init__(self, attrs=None):
        defaults = {
            "data-ara-jalali": "datetime",
            "autocomplete": "off",
            "placeholder": "1403/09/15 14:30",
            "inputmode": "numeric",
            "dir": "ltr",
        }
        if attrs:
            defaults.update(attrs)
        super().__init__(defaults)

    def format_value(self, value):
        if not value:
            return ""
        if isinstance(value, datetime):
            return format_jalali(value, include_time=True)
        if isinstance(value, date):
            return format_jalali(value, include_time=False)
        return str(value)