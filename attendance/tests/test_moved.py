from unittest import mock

from django.test import TestCase


class SiteMovedTests(TestCase):
    def test_off_by_default(self):
        self.assertEqual(self.client.get("/healthz").status_code, 200)

    def test_notice_with_direct_link(self):
        with mock.patch.dict("os.environ", {"SITE_MOVED_TO": "https://new.example.com/"}):
            body = self.client.get("/reports/?a=1").content.decode()
            self.assertIn("עברה לכתובת חדשה", body)
            self.assertIn('href="https://new.example.com/attendance/reports/?a=1"', body)
            self.assertEqual(self.client.get("/healthz").status_code, 200)

    def test_no_open_redirect(self):
        with mock.patch.dict("os.environ", {"SITE_MOVED_TO": "https://new.example.com"}):
            body = self.client.get("//evil.com/x").content.decode()
            self.assertNotIn('href="https://evil', body)
