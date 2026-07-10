"""
JWT token schemas.
"""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel


class TokenPayload(BaseModel):
    """
    Decoded JWT payload.
    """

    sub: str

    type: str

    exp: int

    iat: int

    model_config = {
        "extra": "allow",
    }

    def additional_claims(self) -> dict[str, Any]:
        """
        Return custom claims excluding standard JWT fields.
        """
        excluded = {"sub", "type", "exp", "iat"}
        return {
            key: value
            for key, value in self.model_dump().items()
            if key not in excluded
        }
