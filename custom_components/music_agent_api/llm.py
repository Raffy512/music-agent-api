"""LLM API exposing only the MusicAgent scripts."""

from __future__ import annotations

from homeassistant.core import HomeAssistant
from homeassistant.helpers import llm
from homeassistant.helpers.llm import (
    API,
    APIInstance,
    ActionTool,
    LLMContext,
    selector_serializer,
)

from .const import API_ID, API_NAME, MUSIC_SCRIPTS


class MusicScriptTool(ActionTool):
    """A script tool with the clean music_* name used by the prompt."""

    def __init__(self, hass: HomeAssistant, action: str) -> None:
        super().__init__(hass, "script", action)
        self.name = action
        if state := hass.states.get(f"script.{action}"):
            self.title = state.name


class MusicAgentAPI(API):
    """LLM API with exactly the MusicAgent scripts and no device context."""

    def __init__(self, hass: HomeAssistant) -> None:
        super().__init__(hass=hass, id=API_ID, name=API_NAME)

    async def async_get_api_instance(
        self, llm_context: LLMContext
    ) -> APIInstance:
        """Return the music-only tool set."""
        tools = [
            MusicScriptTool(self.hass, action)
            for action in MUSIC_SCRIPTS
            if self.hass.states.get(f"script.{action}") is not None
        ]
        return APIInstance(
            api=self,
            api_prompt="",
            llm_context=llm_context,
            tools=tools,
            custom_serializer=selector_serializer,
        )
