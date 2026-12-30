"""Check the intentionally limited technical bootstrap surface."""

import unittest

import httpx

from app.main import app


class HealthTests(unittest.IsolatedAsyncioTestCase):
    async def test_health_reports_liveness_only(self) -> None:
        async with httpx.AsyncClient(
            transport=httpx.ASGITransport(app=app), base_url="http://test"
        ) as client:
            response = await client.get("/health")
        self.assertEqual(200, response.status_code)
        self.assertEqual({"status": "ok"}, response.json())

    async def test_no_banking_or_documentation_endpoints(self) -> None:
        async with httpx.AsyncClient(
            transport=httpx.ASGITransport(app=app), base_url="http://test"
        ) as client:
            for path in ("/", "/ready", "/docs", "/openapi.json", "/accounts", "/transfers"):
                with self.subTest(path=path):
                    response = await client.get(path)
                    self.assertEqual(404, response.status_code)
            self.assertEqual(405, (await client.post("/health")).status_code)


if __name__ == "__main__":
    unittest.main()
