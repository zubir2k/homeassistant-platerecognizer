"""Tests for Plate Recognizer diagnostics."""
from __future__ import annotations

from homeassistant.components.diagnostics import REDACTED
from homeassistant.core import HomeAssistant
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.platerecognizer.const import OPT_TOKEN
from custom_components.platerecognizer.diagnostics import (
    async_get_config_entry_diagnostics,
)


async def test_diagnostics_redacts_api_token(
    hass: HomeAssistant, mock_config_entry: MockConfigEntry
) -> None:
    """Test diagnostics redacts the API token and includes scanner metadata."""
    mock_config_entry.add_to_hass(hass)
    assert await hass.config_entries.async_setup(mock_config_entry.entry_id)
    await hass.async_block_till_done()

    diag = await async_get_config_entry_diagnostics(hass, mock_config_entry)

    assert diag["entry"]["data"][OPT_TOKEN] == REDACTED
    assert "mock_token_123" not in str(diag)
    assert diag["scanner"]["camera"] == "camera.front_door"
    assert diag["scanner"]["is_local"] is False
    assert diag["scanner"]["last_scan"]["reads_count"] == 0
