"""האתר עבר לכתובת חדשה: כשמוגדר `SITE_MOVED_TO` כל כניסה בכתובת הזאת רואה הודעה עם קישור ישיר
לאותו עמוד במערכת החדשה (תחת /attendance/). בלי המשתנה אין שום השפעה."""
import os
from html import escape

from django.http import HttpResponse

# בדיקת תקינות, קבצים סטטיים וקו הטלפון (למקרה שקו עוד מפנה לכאן) נשארים פתוחים
_OPEN_PREFIXES = ("/healthz", "/static/", "/phone/")

PAGE = """<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">
<title>המערכת עברה כתובת</title>
<style>body{{font-family:Arial,sans-serif;background:#f6f7fb;color:#1d2433;display:grid;place-items:center;min-height:90vh;margin:0}}
main{{background:#fff;border-radius:14px;padding:28px 24px;max-width:460px;text-align:center;box-shadow:0 4px 18px rgba(0,0,0,.08)}}
a.go{{display:inline-block;margin-top:14px;padding:12px 22px;background:#2563eb;color:#fff;border-radius:10px;text-decoration:none;font-weight:bold}}</style>
</head><body><main><h1>המערכת עברה לכתובת חדשה</h1>
<p>הכתובת הזאת כבר לא פעילה. המערכת עברה לשרת חדש.</p>
<a class="go" href="{url}">מעבר למערכת החדשה</a>
<p dir="ltr" style="color:#64748b;font-size:14px">{base}</p></main></body></html>"""


class SiteMovedMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        base = os.environ.get("SITE_MOVED_TO", "").strip().rstrip("/")
        if base.startswith("https://") and not request.path.startswith(_OPEN_PREFIXES):
            path = request.get_full_path()
            if not path.startswith("/") or path.startswith("//") or "\\" in path:
                path = "/"
            response = HttpResponse(PAGE.format(url=escape(base + "/attendance" + path), base=escape(base)))
            response["Cache-Control"] = "no-store"
            return response
        return self.get_response(request)
