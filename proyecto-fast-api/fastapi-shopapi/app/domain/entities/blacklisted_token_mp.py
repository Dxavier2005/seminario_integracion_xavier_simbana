from dataclasses import dataclass
from datetime import datetime


@dataclass
class BlacklistedToken:
    id: int | None
    jti: str
    blacklisted_at: datetime | None = None