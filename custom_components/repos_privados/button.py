"""Look for new releases at once, without waiting for the next check."""

from __future__ import annotations

from homeassistant.components.button import ButtonEntity
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .coordinator import ReleaseCoordinator, ReposPrivadosConfigEntry

PARALLEL_UPDATES = 0


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ReposPrivadosConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    """One button per token."""
    async_add_entities([CheckButton(entry.runtime_data)])


class CheckButton(CoordinatorEntity[ReleaseCoordinator], ButtonEntity):
    """Checks the releases of every repository of the token."""

    _attr_has_entity_name = True
    _attr_translation_key = "check_updates"

    def __init__(self, coordinator: ReleaseCoordinator) -> None:
        super().__init__(coordinator)
        self._attr_unique_id = f"{coordinator.config_entry.entry_id}_check_updates"
        self._attr_device_info = coordinator.token_device

    @property
    def available(self) -> bool:
        """Always there: after a failed check, it is the way to try again."""
        return True

    async def async_press(self) -> None:
        """Check now."""
        await self.coordinator.async_refresh()
