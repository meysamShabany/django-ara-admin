from datetime import date, datetime

from django import forms

from .jalali import jalali_to_gregorian, parse_jalali


class JalaliDateField(forms.DateField):
    def to_python(self, value):
        if value in self.empty_values:
            return None
        if isinstance(value, datetime):
            return value.date()
        if isinstance(value, date):
            return value
        if isinstance(value, str):
            parsed = parse_jalali(value)
            if parsed:
                jy, jm, jd = parsed
                gy, gm, gd = jalali_to_gregorian(jy, jm, jd)
                try:
                    return date(gy, gm, gd)
                except ValueError:
                    pass
        return super().to_python(value)


class JalaliDateTimeField(forms.DateTimeField):
    def to_python(self, value):
        if value in self.empty_values:
            return None
        if isinstance(value, datetime):
            return value
        if isinstance(value, str):
            parts = value.strip().replace("-", "/").split(None, 1)
            date_part = parts[0] if parts else ""
            time_part = parts[1] if len(parts) > 1 else "00:00:00"
            parsed = parse_jalali(date_part)
            if parsed:
                jy, jm, jd = parsed
                gy, gm, gd = jalali_to_gregorian(jy, jm, jd)
                try:
                    tp = time_part.split(":")
                    h = int(tp[0]) if len(tp) >= 1 else 0
                    mi = int(tp[1]) if len(tp) >= 2 else 0
                    sc = int(tp[2].split(".")[0]) if len(tp) >= 3 else 0
                    return datetime(gy, gm, gd, h, mi, sc)
                except (ValueError, IndexError):
                    pass
        return super().to_python(value)