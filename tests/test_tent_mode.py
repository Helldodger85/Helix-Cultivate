"""Tent mode: Full control vs Monitor only (switchable at any time).

Monitor only: every tent actuator (Zone 2 climate gear, exhaust, grow and
supplemental lights, tent fans/breeze) is left alone; the tent's sensors are
still read and hot/cold conditions raise an alert only.
"""
from __future__ import annotations

from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock

import pytest

from custom_components.helix_cultivate.coordinator import HelixCoordinator
from custom_components.helix_cultivate.select import SELECT_DESCRIPTIONS


def _arm(engine, mock_coord, mode):
    mock_coord._config["tent_mode"] = mode
    engine._conditioning_room_enabled = lambda: False
    engine._drying_environment_enabled = lambda: False
    engine._outdoor_temp_c = lambda: None
    engine._outdoor_rh_pct = lambda: None
    engine._handle_thermal_runaway = AsyncMock(return_value=False)
    engine._handle_light_high_temp_dim = AsyncMock()
    engine._handle_dew_point_risk = AsyncMock(return_value=False)
    engine._check_zone1_heater_cutoff = AsyncMock()
    engine._control_exhaust = AsyncMock(return_value=42.0)
    engine._control_zone = AsyncMock(return_value=None)
    engine._check_stratification = AsyncMock()
    engine._check_light_leak = AsyncMock()


async def _run(engine, temp):
    return await engine.run(
        upper_temp=temp, upper_rh=60.0, mid_temp=temp, mid_rh=60.0,
        lower_temp=temp, lower_rh=60.0, lung_temp=18.0, lung_rh=60.0,
        leaf_vpd=1.0, upper_enthalpy=None, lung_enthalpy=None,
        sensor_dropout=False, lights_on=True,
    )


@pytest.mark.asyncio
async def test_monitor_only_touches_no_tent_gear(engine, mock_coord):
    _arm(engine, mock_coord, "monitor_only")
    out = await _run(engine, 25.0)
    engine._control_exhaust.assert_not_awaited()
    engine._control_zone.assert_not_awaited()
    engine._check_stratification.assert_not_awaited()
    engine._handle_thermal_runaway.assert_not_awaited()
    engine._handle_light_high_temp_dim.assert_not_awaited()
    engine._handle_dew_point_risk.assert_not_awaited()
    assert out["exhaust_pct"] is None
    assert out["thermal_runaway"] is False and out["cold_emergency"] is False
    mock_coord.hass.services.async_call.assert_not_awaited()


@pytest.mark.asyncio
async def test_monitor_only_hot_tent_alerts_once_and_changes_nothing(engine, mock_coord):
    _arm(engine, mock_coord, "monitor_only")
    await _run(engine, mock_coord._config["thermal_runaway_c"] + 2)
    assert mock_coord._notify_critical.await_count == 1
    assert "NOT changed anything" in mock_coord._notify_critical.await_args.kwargs["message"]  # no exhaust mapped
    await _run(engine, mock_coord._config["thermal_runaway_c"] + 2)   # same episode
    assert mock_coord._notify_critical.await_count == 1
    engine._control_exhaust.assert_not_awaited()
    mock_coord.hass.services.async_call.assert_not_awaited()


@pytest.mark.asyncio
async def test_monitor_only_cold_tent_alerts_once_and_rearms(engine, mock_coord):
    _arm(engine, mock_coord, "monitor_only")
    await _run(engine, 14.0)
    await _run(engine, 14.5)
    assert mock_coord._notify_critical.await_count == 1
    await _run(engine, 17.0)          # recovered past the band: re-arm
    await _run(engine, 14.0)
    assert mock_coord._notify_critical.await_count == 2


@pytest.mark.asyncio
async def test_full_control_still_drives_the_tent(engine, mock_coord):
    _arm(engine, mock_coord, "full_control")
    out = await _run(engine, 25.0)
    engine._control_exhaust.assert_awaited_once()
    engine._control_zone.assert_awaited()          # Zone 2
    assert out["exhaust_pct"] == 42.0


@pytest.mark.asyncio
async def test_toggle_back_to_full_control_resumes_control(engine, mock_coord):
    _arm(engine, mock_coord, "monitor_only")
    await _run(engine, 25.0)
    engine._control_exhaust.assert_not_awaited()
    mock_coord._config["tent_mode"] = "full_control"      # the toggle flicked back
    await _run(engine, 25.0)
    engine._control_exhaust.assert_awaited_once()


def test_select_entity_toggles_both_ways_and_resets_alert_state():
    desc = next(d for d in SELECT_DESCRIPTIONS if d.key == "tent_mode")
    assert desc.options_list == ["full_control", "monitor_only"]
    c = MagicMock()
    c._config = {}
    assert desc.value_fn(c) == "full_control"            # default
    c._tent_hot_alerted = c._tent_cold_alerted = True
    desc.set_fn(c, "monitor_only")
    assert c._config["tent_mode"] == "monitor_only"
    c.queue_option_write.assert_called_with("tent_mode", "monitor_only")
    assert c._tent_hot_alerted is False and c._tent_cold_alerted is False
    desc.set_fn(c, "full_control")
    assert desc.value_fn(c) == "full_control"


def _fake(mode):
    fake = SimpleNamespace(
        _config={"tent_mode": mode},
        _light_safety_cap_pct=None,
        _light_applied_pct=0.0,
        _light_off_since=None,
        _hid_restrike_delay_logged=False,
        hass=SimpleNamespace(
            states=SimpleNamespace(get=lambda _e: SimpleNamespace(state="off", attributes={})),
            services=SimpleNamespace(async_call=AsyncMock()),
        ),
    )
    fake._get = lambda key, default=None: fake._config.get(key, default)
    fake.tent_controlled = lambda: HelixCoordinator.tent_controlled(fake)
    fake._is_fan_tier_enabled = lambda _t: True
    fake._get_tier_fans = lambda _t: ["fan.tent"]
    return fake


@pytest.mark.asyncio
async def test_coordinator_choke_points_are_silent_in_monitor_only():
    fake = _fake("monitor_only")
    await HelixCoordinator._apply_grow_light_schedule(fake, "light.grow", 80.0)
    await HelixCoordinator._apply_fan_speed_to_tier(fake, "upper", 70.0)
    await HelixCoordinator._control_light_schedule(fake)
    fake.hass.services.async_call.assert_not_awaited()


@pytest.mark.asyncio
async def test_coordinator_choke_points_work_in_full_control():
    fake = _fake("full_control")
    await HelixCoordinator._apply_grow_light_schedule(fake, "light.grow", 80.0)
    assert fake.hass.services.async_call.await_count >= 1


# ── Monitor-only exception: hot runaway forces the exhaust to 100% ───────────

def _exhaust(mock_coord, state="on", pct=40):
    mock_coord._config["exhaust_fan"] = "fan.exhaust"
    mock_coord.hass.states.get.side_effect = lambda eid: SimpleNamespace(
        state=state, attributes={"percentage": pct}
    )


def _fan_calls(mock_coord):
    return [c.args[:3] for c in mock_coord.hass.services.async_call.await_args_list]


@pytest.mark.asyncio
async def test_monitor_only_hot_runaway_forces_exhaust_to_100_and_nothing_else(engine, mock_coord):
    _arm(engine, mock_coord, "monitor_only")
    engine._control_exhaust = AsyncMock()          # the normal controller must stay idle
    _exhaust(mock_coord)
    hot = mock_coord._config["thermal_runaway_c"] + 2
    await _run(engine, hot)
    calls = _fan_calls(mock_coord)
    assert ("fan", "set_percentage", {"entity_id": "fan.exhaust", "percentage": 100}) in calls
    assert all(c[0] == "fan" for c in calls)       # no heaters, lights or AC touched
    engine._control_exhaust.assert_not_awaited()
    assert "forced the exhaust fan to 100%" in mock_coord._notify_critical.await_args.kwargs["message"]
    await _run(engine, hot)                         # re-asserted every tick
    assert _fan_calls(mock_coord).count(
        ("fan", "set_percentage", {"entity_id": "fan.exhaust", "percentage": 100})) == 2


@pytest.mark.asyncio
async def test_exhaust_override_holds_until_one_degree_below_then_restores_prior_speed(engine, mock_coord):
    _arm(engine, mock_coord, "monitor_only")
    _exhaust(mock_coord, pct=40)
    limit = mock_coord._config["thermal_runaway_c"]
    await _run(engine, limit + 1)
    mock_coord.hass.services.async_call.reset_mock()
    await _run(engine, limit - 0.5)                 # below the ceiling, inside the band: still 100%
    assert ("fan", "set_percentage", {"entity_id": "fan.exhaust", "percentage": 100}) in _fan_calls(mock_coord)
    mock_coord.hass.services.async_call.reset_mock()
    await _run(engine, limit - 1.5)                 # cooled past the band: released, prior speed restored
    assert _fan_calls(mock_coord) == [("fan", "set_percentage", {"entity_id": "fan.exhaust", "percentage": 40})]
    assert mock_coord._tent_exhaust_override_active is False
    mock_coord.hass.services.async_call.reset_mock()
    await _run(engine, limit - 1.5)                 # nothing further once released
    mock_coord.hass.services.async_call.assert_not_awaited()


@pytest.mark.asyncio
async def test_exhaust_override_restores_off_state(engine, mock_coord):
    _arm(engine, mock_coord, "monitor_only")
    _exhaust(mock_coord, state="off", pct=None)
    limit = mock_coord._config["thermal_runaway_c"]
    await _run(engine, limit + 1)
    mock_coord.hass.services.async_call.reset_mock()
    await _run(engine, limit - 2)
    assert _fan_calls(mock_coord) == [("fan", "turn_off", {"entity_id": "fan.exhaust"})]


@pytest.mark.asyncio
async def test_no_exhaust_override_below_ceiling(engine, mock_coord):
    _arm(engine, mock_coord, "monitor_only")
    _exhaust(mock_coord)
    await _run(engine, mock_coord._config["thermal_runaway_c"] - 3)
    mock_coord.hass.services.async_call.assert_not_awaited()
