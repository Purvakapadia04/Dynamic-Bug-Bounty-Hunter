from pydantic import BaseModel, HttpUrl


class ScanRequest(BaseModel):
    target: HttpUrl
    attack_type: str