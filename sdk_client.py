"""Client for the on-premise document service (port 8082)."""
import base64
import os

import httpx


class DocumentClient:
    def __init__(self, base_url: str | None = None) -> None:
        self.base_url = base_url or os.environ.get("FACE_SDK_URL", "http://127.0.0.1:8082")

    def check(self, image: bytes) -> dict:
        resp = httpx.post(
            f"{self.base_url}/api/v1/documents/process",
            json={"images": [{"image": base64.b64encode(image).decode()}], "options": {}},
            timeout=60,
        )
        data = resp.json()
        code = data.get("errorCode")
        return {"passed": code == 0, "documentName": data.get("documentName"), "errorCode": code}
