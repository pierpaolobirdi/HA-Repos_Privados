"""El botón «Buscar actualizaciones» y la frecuencia de las comprobaciones."""

from __future__ import annotations

from datetime import timedelta

from homeassistant.core import HomeAssistant
from homeassistant.helpers import entity_registry as er
from homeassistant.util import dt as dt_util
from pytest_homeassistant_custom_component.common import MockConfigEntry, async_fire_time_changed

from custom_components.repos_privados.const import DOMAIN

from .conftest import FakeGitHub, release


def _consultas(github: FakeGitHub) -> int:
    return len(github.mock.mock_calls)


async def test_boton_y_frecuencia(hass: HomeAssistant, github: FakeGitHub, entry: MockConfigEntry) -> None:
    github.user()
    github.repository()
    github.releases([release("v1.0.0")])
    await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()
    boton = er.async_get(hass).async_get_entity_id("button", DOMAIN, f"{entry.entry_id}_check_updates")
    assert boton is not None
    antes = _consultas(github)

    async_fire_time_changed(hass, dt_util.utcnow() + timedelta(hours=5))
    await hass.async_block_till_done()
    assert _consultas(github) == antes

    await hass.services.async_call("button", "press", {"entity_id": boton}, blocking=True)
    pulsado = _consultas(github)
    assert pulsado > antes

    async_fire_time_changed(hass, dt_util.utcnow() + timedelta(hours=6, minutes=1))
    await hass.async_block_till_done()
    assert _consultas(github) > pulsado
