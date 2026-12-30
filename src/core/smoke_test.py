"""Verify the running core liveness-only contract using the Python stdlib."""
import json
import sys
from urllib.error import HTTPError
from urllib.request import urlopen


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python3 smoke_test.py http://127.0.0.1:8080")

    base_url = sys.argv[1].rstrip("/")
    with urlopen(f"{base_url}/health", timeout=5) as response:
        assert response.status == 200
        assert json.load(response) == {"status": "ok"}

    # Ensure there is no general landing route or financial interface.
    for path in ("/", "/ready", "/accounts"):
        try:
            with urlopen(f"{base_url}{path}", timeout=5):
                raise AssertionError(f"Unexpected exposed endpoint: {path}")
        except HTTPError as error:
            assert error.code == 404, f"{path} returned {error.code}"

    print("Core liveness-only smoke test passed.")


if __name__ == "__main__":
    main()
