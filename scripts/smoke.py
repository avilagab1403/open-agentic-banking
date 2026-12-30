"""Verify bootstrap liveness and absence of banking functionality."""
import json
import time
import urllib.error
import urllib.request

def request(url: str) -> tuple[int, bytes]:
    try:
        with urllib.request.urlopen(url, timeout=3) as response:
            return response.status, response.read()
    except urllib.error.HTTPError as error:
        return error.code, error.read()

def verify() -> None:
    for base in ("http://127.0.0.1:8081", "http://127.0.0.1:8082"):
        deadline = time.monotonic() + 60
        while True:
            try:
                code, body = request(base + "/health")
                if code == 200 and json.loads(body) == {"status": "ok"}:
                    break
            except (OSError, ValueError):
                pass
            if time.monotonic() >= deadline:
                raise RuntimeError(f"Health check failed: {base}")
            time.sleep(1)
        for path in ("/accounts", "/transfers", "/ready"):
            code, _ = request(base + path)
            assert code == 404, f"Unexpected endpoint: {base}{path} ({code})"
    deadline = time.monotonic() + 60
    while True:
        try:
            code, body = request("http://127.0.0.1:8083/")
            if code == 200 and b"<html" in body.lower():
                break
        except OSError:
            pass
        if time.monotonic() >= deadline:
            raise RuntimeError("Channel HTML unavailable")
        time.sleep(1)
    print("Bootstrap HTTP smoke checks passed; no banking/security readiness implied.")

if __name__ == "__main__":
    verify()
