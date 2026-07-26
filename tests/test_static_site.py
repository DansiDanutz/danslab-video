import base64
import hashlib
import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).parents[1]
HTML = (ROOT / "index.html").read_text(encoding="utf-8")


class StaticSiteTests(unittest.TestCase):
    def test_episode_catalog_contains_nine_bounded_entries(self):
        entries = re.findall(
            r"\{ n:'(\d{2})', title:'([^']+)',.*?yt:'([^']*)' \}",
            HTML,
        )

        self.assertEqual([entry[0] for entry in entries], [f"{i:02d}" for i in range(1, 10)])
        for _, title, youtube_id in entries:
            self.assertTrue(title)
            self.assertRegex(youtube_id, r"^$|^[A-Za-z0-9_-]{11}$")

    def test_vercel_headers_pin_the_inline_script_and_browser_boundaries(self):
        config = json.loads((ROOT / "vercel.json").read_text(encoding="utf-8"))
        headers = {
            item["key"].lower(): item["value"]
            for rule in config["headers"]
            if rule["source"] == "/(.*)"
            for item in rule["headers"]
        }

        script = re.search(r"<script>(.*?)</script>", HTML, re.DOTALL)
        self.assertIsNotNone(script)
        digest = base64.b64encode(
            hashlib.sha256(script.group(1).encode("utf-8")).digest()
        ).decode("ascii")
        policy = headers["content-security-policy"]

        self.assertIn(f"script-src 'self' 'sha256-{digest}'", policy)
        self.assertIn("object-src 'none'", policy)
        self.assertIn("base-uri 'none'", policy)
        self.assertIn("frame-ancestors 'none'", policy)
        self.assertEqual(headers["x-content-type-options"], "nosniff")
        self.assertEqual(headers["referrer-policy"], "strict-origin-when-cross-origin")


if __name__ == "__main__":
    unittest.main()
