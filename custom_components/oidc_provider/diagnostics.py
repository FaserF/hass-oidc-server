"""Diagnostics support for OIDC Provider."""

from __future__ import annotations

from typing import Any

from homeassistant.components.diagnostics import async_redact_data
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant

TO_REDACT = {
    "client_secret",
    "client_id",
    "private_key",
    "signing_key",
    "jwk",
    "jwks",
    "token",
    "access_token",
    "refresh_token",
    "password",
    "secret",
    "issuer",
    "redirect_uri",
    "redirect_uris",
    "authorization",
    "email",
    "sub",
}
ISSUE_KEYS_TO_REDACT = TO_REDACT | {"entry_title"}


async def async_get_config_entry_diagnostics(
    hass: HomeAssistant, entry: ConfigEntry
) -> dict[str, Any]:
    """Return redacted diagnostics for an OIDC Provider config entry."""
    return {
        "entry": {
            "entry_id": entry.entry_id,
            "version": entry.version,
            "domain": entry.domain,
            "data": async_redact_data(dict(entry.data), TO_REDACT),
            "options": async_redact_data(dict(entry.options), TO_REDACT),
        },
    }
