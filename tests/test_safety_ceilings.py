"""Safety ceiling behaviour: thermal runaway (hot) and cold emergency.

Hot: light fully off and held off, all heating off, cooling forced ON
(reverse-cycle units switched heat -> cool, discrete AC turned on, anti-short-
cycle dwell overridden). Cold: all heating forced on, reverse-cycle switched
to heat, discrete AC off, light never raised, exhaust held at its minimum.
"""
from __future__ import annotations

from types import SimpleNamespace
from unittest.mock import AsyncMock

import pytest
from homeassistant.util import dt as dt_util


def _state(state="on", **attrs):
    return SimpleNamespace(state=state, attributes=attrs)


def _calls(mock_coord, domain, service):
    return [
        c.args[2]
        for c in mock_coord.hass.services.async_call.await_args_list
        if c.args[:2] == (domain, service)
    ]


@pytest.fixture
def hot(mock_coord):
    mock_coord._config.update(
        {
            "zone1_heater": "switch.z1_heater",
            "zone1_backup_heater": "switch.z1_backup",
            "zone2_heater": "switch.z2_heater",
            "zone1_reverse_cycle": "climate.z1_rc",
            "zone2_ac": "switch.z2_ac",
            "zone2_grow_light": "light.grow",
        }
    )
    mock_coord.hass.states.get.side_effect = lambda eid: (
        _state("heat", hvac_modes=["heat", "cool", "off"])
        if eid.startswith("climate.")
        else _state("on")
    )
    return mock_coord


@pytest.mark.asyncio
async def test_runaway_switches_reverse_cycle_to_cool_not_off(engine, hot):
    assert await engine._handle_thermal_runaway(hot._config["thermal_runaway_c"] + 1) is True
    modes = [c for c in _calls(hot, "climate", "set_hvac_mode") if c["entity_id"] == "climate.z1_rc"]
    assert modes and modes[-1]["hvac_mode"] == "cool"
    assert all(m["hvac_mode"] != "off" for m in modes)


@pytest.mark.asyncio
async def test_runaway_turns_on_discrete_ac_even_inside_dwell(engine, hot):
    hot._last_compressor_off = {"zone2_ac": dt_util.utcnow()}  # just switched off
    await engine._handle_thermal_runaway(hot._config["thermal_runaway_c"] + 1)
    assert {"entity_id": "switch.z2_ac"} in _calls(hot, "switch", "turn_on")


@pytest.mark.asyncio
async def test_runaway_light_off_and_held_off(engine, hot):
    await engine._handle_thermal_runaway(hot._config["thermal_runaway_c"] + 1)
    assert hot._light_safety_cap_pct == 0.0
    assert {"entity_id": "light.grow"} in _calls(hot, "light", "turn_off")


@pytest.mark.asyncio
async def test_runaway_does_not_crash_when_alert_flag_was_never_set(engine, hot):
    # A restart landing mid-heatwave: the flag has never been assigned.
    del hot._thermal_runaway_alerted
    assert await engine._handle_thermal_runaway(hot._config["thermal_runaway_c"] + 1) is True
    assert hot._notify_critical.await_count == 2


@pytest.mark.asyncio
async def test_cold_emergency_forces_heat_and_never_raises_light(engine, hot):
    hot._light_applied_pct = 60.0
    # The unit is currently cooling, so the emergency must flip it to heat.
    hot.hass.states.get.side_effect = lambda eid: (
        _state("cool", hvac_modes=["heat", "cool", "off"])
        if eid.startswith("climate.")
        else _state("on")
    )
    low = 15.0
    assert await engine._handle_cold_emergency(low - 1) is True

    on = _calls(hot, "switch", "turn_on")
    for eid in ("switch.z1_heater", "switch.z1_backup", "switch.z2_heater"):
        assert {"entity_id": eid} in on
    # reverse-cycle -> heat, discrete AC -> off
    modes = [c for c in _calls(hot, "climate", "set_hvac_mode") if c["entity_id"] == "climate.z1_rc"]
    assert modes and modes[-1]["hvac_mode"] == "heat"
    assert {"entity_id": "switch.z2_ac"} in _calls(hot, "switch", "turn_off")
    # light held at the current level, never raised
    assert hot._light_safety_cap_pct == 60.0
    assert hot._notify_critical.await_count == 1

    # Second tick in the same episode: no repeat notification.
    await engine._handle_cold_emergency(low - 1)
    assert hot._notify_critical.await_count == 1


@pytest.mark.asyncio
async def test_cold_emergency_not_triggered_above_ceiling(engine, hot):
    assert await engine._handle_cold_emergency(16.0) is False
    assert hot._notify_critical.await_count == 0
    assert hot._light_safety_cap_pct is None


@pytest.mark.asyncio
async def test_cold_emergency_hysteresis(engine, hot):
    await engine._handle_cold_emergency(14.0)            # enter
    assert await engine._handle_cold_emergency(15.5) is True   # inside recovery band: stay
    assert await engine._handle_cold_emergency(16.1) is False  # >= low + 1.0: leave
    assert hot._cold_emergency_alerted is False


@pytest.mark.asyncio
async def test_exhaust_held_at_minimum_in_cold_emergency(engine, hot):
    hot._config["exhaust_fan"] = "fan.exhaust"
    hot._config["exhaust_min_pct"] = 25.0
    pct = await engine._control_exhaust(
        leaf_vpd=1.0, canopy_temp=14.0, upper_enthalpy=None, lung_enthalpy=None,
        sensor_dropout=False, lights_on=True, thermal_runaway=False,
        cold_emergency=True,
    )
    assert pct == 25.0


@pytest.mark.asyncio
async def test_light_cap_applies_in_coordinator_schedule_choke_point():
    """The cap must clamp whatever the schedule asks for."""
    from custom_components.helix_cultivate.coordinator import HelixCoordinator

    fake = SimpleNamespace(
        _light_safety_cap_pct=0.0,
        hass=SimpleNamespace(
            states=SimpleNamespace(get=lambda _e: _state("off")),
            services=SimpleNamespace(async_call=AsyncMock()),
        ),
        _light_off_since=None,
        _hid_restrike_delay_logged=False,
        _light_applied_pct=0.0,
        _get=lambda *_a, **_k: None,
        tent_controlled=lambda: True,
    )
    await HelixCoordinator._apply_grow_light_schedule(fake, "light.grow", 80.0)
    calls = [c.args[:2] for c in fake.hass.services.async_call.await_args_list]
    assert ("light", "turn_on") not in calls


@pytest.mark.asyncio
async def test_runaway_notification_warns_when_compressor_protection_overridden(engine, hot):
    hot._last_compressor_off = {"zone2_ac": dt_util.utcnow()}
    await engine._handle_thermal_runaway(hot._config["thermal_runaway_c"] + 1)
    msgs = [c.kwargs["message"] for c in hot._notify_critical.await_args_list]
    assert any("compressor short-cycle protection was overridden for zone2" in m for m in msgs)


@pytest.mark.asyncio
async def test_runaway_notification_has_no_override_warning_when_not_needed(engine, hot):
    hot._last_compressor_off = {}
    await engine._handle_thermal_runaway(hot._config["thermal_runaway_c"] + 1)
    msgs = [c.kwargs["message"] for c in hot._notify_critical.await_args_list]
    assert not any("overridden" in m for m in msgs)
