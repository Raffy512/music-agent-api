"""MusicAgent-only LLM API for Home Assistant."""

from __future__ import annotations

from homeassistant.core import HomeAssistant

from .const import DOMAIN
from .llm import MusicAgentAPI
from homeassistant.helpers import llm


async def async_setup_entry(hass: HomeAssistant, entry) -> bool:
    """Set up the MusicAgent API from a config entry."""
    unregister = llm.async_register_api(hass, MusicAgentAPI(hass))
    entry.async_on_unload(unregister)
    return True


async def async_unload_entry(hass: HomeAssistant, entry) -> bool:
    """Unload the MusicAgent API."""
    return True
