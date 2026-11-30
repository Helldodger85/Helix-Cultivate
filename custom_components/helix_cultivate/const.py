"""Constants for the Helix Cultivate integration."""
from __future__ import annotations

from datetime import timedelta
from typing import Any

# ── Integration identity ─────────────────────────────────────────────────────
DOMAIN: str = "helix_cultivate"
CONFIG_VERSION: int = 1
CONFIG_MINOR_VERSION: int = 9

# ── Coordinator ──────────────────────────────────────────────────────────────
COORDINATOR_UPDATE_INTERVAL: timedelta = timedelta(seconds=30)

# Debounce window for persistent number/select setters writing to config-entry
# options. Batches rapid successive slider drags into a single options write
# (and therefore a single reload), instead of one reload per change.
OPTIONS_WRITE_DEBOUNCE_SEC: float = 1.5

# Continuous minutes leaf VPD may sit outside [vpd_target_min, vpd_target_max]
# before it's treated as chronic/sustained drift (as opposed to an instant
# threshold breach) and fires helix_cultivate_chronic_drift_detected.
CHRONIC_VPD_DRIFT_DWELL_MIN: float = 240.0  # 4 hours

# ── Canopy uniformity diagnostic ─────────────────────────────────────────────
# Spread (max - min) across active sensor *layers* (upper, plus mid/lower if
# their sensor toggle is enabled) that counts as a gradient worth flagging,
# once sustained for CANOPY_UNIFORMITY_DWELL_MIN.
CANOPY_UNIFORMITY_TEMP_DELTA_C: float = 2.0
CANOPY_UNIFORMITY_RH_DELTA_PCT: float = 8.0
CANOPY_UNIFORMITY_DWELL_MIN: float = 15.0

# ── Topology modes ───────────────────────────────────────────────────────────
TOPOLOGY_COORDINATED: str = "coordinated"
TOPOLOGY_STANDALONE: str = "standalone"

TOPOLOGY_OPTIONS: list[str] = [TOPOLOGY_COORDINATED, TOPOLOGY_STANDALONE]

TOPOLOGY_LABELS: dict[str, str] = {
    TOPOLOGY_COORDINATED: "Coordinated (Primary Grow Space + Conditioning Room)",
    TOPOLOGY_STANDALONE: "Standalone (Primary Grow Space Only)",
}

# ── Zone identifiers ─────────────────────────────────────────────────────────
ZONE_LUNG: str = "zone_lung"
ZONE_TENT: str = "zone_tent"

# ── Zone types (Phase 1 active; Phase 2 stubs for forward-compatibility) ─────
ZONE_TYPE_CLIMATE: str = "climate"
ZONE_TYPE_FERTIGATION_INDOOR: str = "fertigation"  # Phase 2 stub
ZONE_TYPE_IRRIGATION_OUTDOOR: str = "irrigation"   # Phase 2 stub

# ── Zone profile types ────────────────────────────────────────────────────────
ZONE_PROFILE_CULTIVATION: str = "cultivation"    # Primary grow spaces
ZONE_PROFILE_CONDITIONING: str = "conditioning"  # Conditioning / lung room
ZONE_PROFILE_DRYING: str = "drying"              # Dedicated drying room

# ── Feature flags ────────────────────────────────────────────────────────────
FEATURE_CLIMATE: str = "climate"
FEATURE_FERTIGATION: str = "fertigation"  # Phase 2 stub

# ── Control algorithms ───────────────────────────────────────────────────────
ALGO_BANG_BANG: str = "bang_bang"
ALGO_PID: str = "pid"

ALGO_OPTIONS: list[str] = [ALGO_BANG_BANG, ALGO_PID]

ALGO_LABELS: dict[str, str] = {
    ALGO_BANG_BANG: "Bang-Bang (Hysteresis)",
    ALGO_PID: "True PID Control",
}

# ── Fan tiers ────────────────────────────────────────────────────────────────
FAN_TIER_UPPER: str = "upper"
FAN_TIER_MID: str = "mid"
FAN_TIER_LOWER: str = "lower"

FAN_TIERS: list[str] = [FAN_TIER_UPPER, FAN_TIER_MID, FAN_TIER_LOWER]

# ── Fan control modes ────────────────────────────────────────────────────────
FAN_CONTROL_PWM_10STEP: str = "pwm_10step"
FAN_CONTROL_CONTINUOUS: str = "continuous"
FAN_CONTROL_BANG_BANG: str = "bang_bang"

FAN_CONTROL_OPTIONS: list[str] = [
    FAN_CONTROL_PWM_10STEP,
    FAN_CONTROL_CONTINUOUS,
    FAN_CONTROL_BANG_BANG,
]

FAN_CONTROL_LABELS: dict[str, str] = {
    FAN_CONTROL_PWM_10STEP: "PWM 10-Step (10% increments)",
    FAN_CONTROL_CONTINUOUS: "Continuous 0–100%",
    FAN_CONTROL_BANG_BANG: "Bang-Bang Switched Relay",
}

# ── Breeze engine parameters ─────────────────────────────────────────────────
# v1.6.0 Part 2: widened from 8-25s to 60-90s — the shorter interval read as
# unnatural fan-hunting rather than gentle gusting.
BREEZE_INTERVAL_MIN_SEC: int = 60
BREEZE_INTERVAL_MAX_SEC: int = 90

# ── Grow stages ──────────────────────────────────────────────────────────────
STAGE_GERMINATION: str = "germination"
STAGE_SEEDLING: str = "seedling"
STAGE_EARLY_VEG: str = "early_veg"
STAGE_LATE_VEG: str = "late_veg"
STAGE_STRETCH: str = "stretch"
STAGE_PEAK_FLOWER: str = "peak_flower"
STAGE_RIPENING: str = "ripening"
STAGE_DRYING: str = "drying"

STAGE_SEQUENCE: list[str] = [
    STAGE_GERMINATION,
    STAGE_SEEDLING,
    STAGE_EARLY_VEG,
    STAGE_LATE_VEG,
    STAGE_STRETCH,
    STAGE_PEAK_FLOWER,
    STAGE_RIPENING,
    STAGE_DRYING,
]

STAGE_LABELS: dict[str, str] = {
    STAGE_GERMINATION: "Germination",
    STAGE_SEEDLING: "Seedling",
    STAGE_EARLY_VEG: "Early Veg",
    STAGE_LATE_VEG: "Late Veg",
    STAGE_STRETCH: "Stretch / Pre-Flower",
    STAGE_PEAK_FLOWER: "Peak Flower",
    STAGE_RIPENING: "Ripening / Flush",
    STAGE_DRYING: "Drying",
}

# Default stage durations (days) used when no recipe is loaded
STAGE_DEFAULT_DURATIONS: dict[str, int] = {
    STAGE_GERMINATION: 4,
    STAGE_SEEDLING: 10,
    STAGE_EARLY_VEG: 14,
    STAGE_LATE_VEG: 14,
    STAGE_STRETCH: 14,
    STAGE_PEAK_FLOWER: 28,
    STAGE_RIPENING: 14,
    STAGE_DRYING: 10,
}

# ── Cycle lifecycle (Part 1) ──────────────────────────────────────────────────
# A genuine "hasn't been explicitly started yet" state, distinct from any
# real stage — previously StageManager initialised straight into
# STAGE_GERMINATION the moment the integration was set up, with no way to
# tell "a real cycle is running" from "this is just the software's resting
# default". DEFAULT_CYCLE_STATE ("not_started") applies only to entries
# created from this version onward — existing entries are migrated straight
# to "active" (see async_migrate_entry's v1.7 branch) so nothing already
# tracked is interrupted or reset by this change.
CONF_CYCLE_STATE: str = "cycle_state"
CYCLE_STATE_NOT_STARTED: str = "not_started"
CYCLE_STATE_ACTIVE: str = "active"
DEFAULT_CYCLE_STATE: str = CYCLE_STATE_NOT_STARTED

# ── Zone occupancy (v1.4.0 Part 4) — decoupled from cycle_state ──────────────
# Answers only "is there currently plant material physically in this space",
# never "is a batch still being tracked somewhere". Primary Grow Space's flag
# is set True by start_cycle() and False only by space_now_empty() (which
# only exists when a dedicated Drying Room is configured) — with no
# dedicated Drying Room, drying happens in the same tent and this flag stays
# True for the whole cycle, closing off the exact scenario that could
# otherwise let a dependent zone (e.g. Conditioning Room) destabilize a
# curing harvest. Drying Room's flag clears only at harvest_complete() for
# that specific cycle_id, never at stage-tracking completion alone.
CONF_ZONE2_OCCUPIED: str = "zone2_occupied"
CONF_DRYING_OCCUPIED: str = "drying_occupied"
DEFAULT_ZONE2_OCCUPIED: bool = False
DEFAULT_DRYING_OCCUPIED: bool = False

# Cycle identity — CONF_ZONE2_CYCLE_ID is (re)generated by start_cycle() each
# time a new cycle begins in Primary Grow Space; CONF_DRYING_CYCLE_ID is the
# cycle_id currently occupying the dedicated Drying Room (set by
# space_now_empty(), cleared by harvest_complete() for that batch). The two
# can be genuinely different values at once — a fresh cycle_id germinating
# in a just-freed Primary Grow Space while an older cycle_id is still
# curing in Drying, both open concurrently.
CONF_ZONE2_CYCLE_ID: str = "zone2_cycle_id"
CONF_DRYING_CYCLE_ID: str = "drying_cycle_id"

# ── Cross-zone dependency flags (v1.4.0 Part 3) — explicit, never silently
# inferred. Gate whether Conditioning Room is eligible to run Deep
# Calibration: it may only do so when every zone flagged as depending on it
# is currently unoccupied (Part 3.2). Default suggestion logic lives in the
# frontend (auto-suggests based on what's actually mapped); the persisted
# value itself always reflects an explicit, confirmed grower choice.
CONF_ZONE2_DEPENDS_ON_CONDITIONING: str = "zone2_depends_on_conditioning"
CONF_DRYING_DEPENDS_ON_CONDITIONING: str = "drying_depends_on_conditioning"
# Conservative default — the cost of wrongly assuming independence is a
# ruined harvest, so "depends on Conditioning Room" is the safe fallback
# whenever a grower hasn't yet made an explicit choice.
DEFAULT_DEPENDS_ON_CONDITIONING: bool = True

# ── Day/Night environmental targets per stage (Phase 5) ───────────────────────
STAGE_DAYNIGHT_DEFAULTS: dict[str, dict[str, Any]] = {
    STAGE_GERMINATION: {
        "day_temp_c": 24.0, "night_temp_c": 22.0,
        "day_vpd_min": 0.35, "day_vpd_max": 0.50,
        "night_vpd_min": 0.30, "night_vpd_max": 0.45,
        "light_intensity_pct": 50,
        "fan_speed_pct": 25, "target_dli_mol": 8.0,
    },
    STAGE_SEEDLING: {
        "day_temp_c": 23.5, "night_temp_c": 21.0,
        "day_vpd_min": 0.50, "day_vpd_max": 0.70,
        "night_vpd_min": 0.40, "night_vpd_max": 0.60,
        "light_intensity_pct": 60,
        "fan_speed_pct": 30, "target_dli_mol": 12.0,
    },
    STAGE_EARLY_VEG: {
        "day_temp_c": 24.0, "night_temp_c": 20.0,
        "day_vpd_min": 0.60, "day_vpd_max": 0.90,
        "night_vpd_min": 0.45, "night_vpd_max": 0.65,
        "light_intensity_pct": 70,
        "fan_speed_pct": 35, "target_dli_mol": 25.0,
    },
    STAGE_LATE_VEG: {
        "day_temp_c": 24.0, "night_temp_c": 20.0,
        "day_vpd_min": 0.80, "day_vpd_max": 1.05,
        "night_vpd_min": 0.60, "night_vpd_max": 0.80,
        "light_intensity_pct": 80,
        "fan_speed_pct": 40, "target_dli_mol": 35.0,
    },
    STAGE_STRETCH: {
        "day_temp_c": 25.0, "night_temp_c": 21.0,
        "day_vpd_min": 0.90, "day_vpd_max": 1.15,
        "night_vpd_min": 0.70, "night_vpd_max": 0.90,
        "light_intensity_pct": 90,
        "fan_speed_pct": 45, "target_dli_mol": 40.0,
    },
    STAGE_PEAK_FLOWER: {
        "day_temp_c": 26.0, "night_temp_c": 22.0,
        "day_vpd_min": 1.10, "day_vpd_max": 1.40,
        "night_vpd_min": 0.85, "night_vpd_max": 1.10,
        "light_intensity_pct": 100,
        "fan_speed_pct": 50, "target_dli_mol": 45.0,
    },
    STAGE_RIPENING: {
        "day_temp_c": 24.0, "night_temp_c": 18.0,
        "day_vpd_min": 1.30, "day_vpd_max": 1.55,
        "night_vpd_min": 1.00, "night_vpd_max": 1.25,
        "light_intensity_pct": 85,
        "fan_speed_pct": 45, "target_dli_mol": 38.0,
    },
    STAGE_DRYING: {
        "day_temp_c": 15.5, "night_temp_c": 15.5,
        "day_vpd_min": 1.05, "day_vpd_max": 1.15,
        "night_vpd_min": 1.05, "night_vpd_max": 1.15,
        "light_intensity_pct": 0,
        "fan_speed_pct": 40, "target_dli_mol": 0.0,
    },
}

# ── Progression modes ────────────────────────────────────────────────────────
PROG_MANUAL: str = "manual"
PROG_TIMEFRAME: str = "timeframe"

PROG_OPTIONS: list[str] = [PROG_MANUAL, PROG_TIMEFRAME]

PROG_LABELS: dict[str, str] = {
    PROG_MANUAL: "Manual (locked until changed)",
    PROG_TIMEFRAME: "Timeframe Managed (auto-advance)",
}

# ── Light types ───────────────────────────────────────────────────────────────
LIGHT_LED: str = "led"
LIGHT_FULL_SPECTRUM: str = "full_spectrum_led"
LIGHT_HID: str = "hid_ballast"
LIGHT_QUANTUM_BOARD: str = "quantum_board"
# No longer a Main Lighting fixture type as of the Supplemental Lighting
# system (const still defined so the v1.6 migration can reference it when
# moving any existing zone2_light_type=="supplemental" value to LIGHT_LED).
LIGHT_SUPPLEMENTAL: str = "supplemental"

LIGHT_TYPE_OPTIONS: list[str] = [
    LIGHT_LED,
    LIGHT_FULL_SPECTRUM,
    LIGHT_HID,
    LIGHT_QUANTUM_BOARD,
]

LIGHT_TYPE_LABELS: dict[str, str] = {
    LIGHT_LED: "LED",
    LIGHT_FULL_SPECTRUM: "Full Spectrum LED",
    LIGHT_HID: "HID / Ballast",
    LIGHT_QUANTUM_BOARD: "Quantum Board",
}

# Default leaf-temperature offset per fixture type (°C, leaf below air temp).
# Applied automatically based on zone2_light_type; overridden unconditionally
# by a manually-persisted CONF_LEAF_TEMP_OFFSET_C (see
# HelixCoordinator.effective_leaf_temp_offset_c). Quantum board value is a
# sensible starting default (slightly more negative than standard LED,
# reflecting less radiant heat reaching the canopy), not a precisely
# research-validated figure.
FIXTURE_LEAF_OFFSET_DEFAULTS: dict[str, float] = {
    LIGHT_LED: -2.0,
    LIGHT_FULL_SPECTRUM: -2.5,
    LIGHT_HID: -4.0,
    LIGHT_QUANTUM_BOARD: -2.2,
}

# Default photosynthetic efficacy per fixture type (μmol/J), used by the DLI
# estimation fallback (B7) when no physical PAR/DLI sensor is mapped.
# Quantum board runs slightly higher than standard LED, a sensible default
# rather than a precisely research-validated figure.
FIXTURE_EFFICACY_UMOL_PER_J: dict[str, float] = {
    LIGHT_LED: 2.7,
    LIGHT_FULL_SPECTRUM: 2.5,
    LIGHT_HID: 1.7,
    LIGHT_QUANTUM_BOARD: 2.9,
}

# Minutes an HID/ballast fixture must stay off before it may be re-struck —
# real HID arc tubes need to cool before they can reliably restrike. Reuses
# the anti-short-cycle dwell-timer pattern (see _last_compressor_off).
DEFAULT_HID_RESTRIKE_LOCKOUT_MIN: float = 15.0

# ── Growth mode (autoflower vs. photoperiod) ─────────────────────────────────
CONF_GROWTH_MODE: str = "growth_mode"
GROWTH_MODE_AUTOFLOWER: str = "autoflower"
GROWTH_MODE_PHOTOPERIOD: str = "photoperiod"
GROWTH_MODE_OPTIONS: list[str] = [GROWTH_MODE_AUTOFLOWER, GROWTH_MODE_PHOTOPERIOD]
GROWTH_MODE_LABELS: dict[str, str] = {
    GROWTH_MODE_AUTOFLOWER: "Autoflower (constant schedule)",
    GROWTH_MODE_PHOTOPERIOD: "Photoperiod (Veg / Flower schedules)",
}
DEFAULT_GROWTH_MODE: str = GROWTH_MODE_PHOTOPERIOD

# Autoflower: one constant schedule for the entire grow, regardless of stage.
CONF_AF_LIGHT_HOURS: str = "af_light_hours"
DEFAULT_AF_LIGHT_HOURS: float = 18.0
CONF_AF_LIGHTS_ON_TIME: str = "af_lights_on_time"
DEFAULT_AF_LIGHTS_ON_TIME: str = "06:00"

# Photoperiod: separate Vegetative and Flowering schedules. The stage-group
# mapping below is fixed horticultural consensus, not user-configurable —
# Stretch is the plant's response *after* the light flip, so it belongs to
# the Flowering group. Users wanting a different mapping can still do so via
# recipe export/import YAML.
CONF_PP_VEG_HOURS: str = "pp_veg_hours"
DEFAULT_PP_VEG_HOURS: float = 18.0
CONF_PP_VEG_LIGHTS_ON_TIME: str = "pp_veg_lights_on_time"
DEFAULT_PP_VEG_LIGHTS_ON_TIME: str = "06:00"

CONF_PP_FLOWER_HOURS: str = "pp_flower_hours"
DEFAULT_PP_FLOWER_HOURS: float = 12.0
CONF_PP_FLOWER_LIGHTS_ON_TIME: str = "pp_flower_lights_on_time"
DEFAULT_PP_FLOWER_LIGHTS_ON_TIME: str = "06:00"

PHOTOPERIOD_VEG_STAGES: frozenset[str] = frozenset({
    STAGE_GERMINATION, STAGE_SEEDLING, STAGE_EARLY_VEG, STAGE_LATE_VEG,
})
PHOTOPERIOD_FLOWER_STAGES: frozenset[str] = frozenset({
    STAGE_STRETCH, STAGE_PEAK_FLOWER, STAGE_RIPENING,
})

# ── Sunrise/sunset dimming ramp ───────────────────────────────────────────────
CONF_RAMP_ENABLED: str = "ramp_enabled"
DEFAULT_RAMP_ENABLED: bool = True

CONF_RAMP_PRESET: str = "ramp_preset"
RAMP_PRESET_GENTLE: str = "gentle"
RAMP_PRESET_STANDARD: str = "standard"
RAMP_PRESET_FAST: str = "fast"
RAMP_PRESET_CUSTOM: str = "custom"
RAMP_PRESET_OPTIONS: list[str] = [
    RAMP_PRESET_GENTLE, RAMP_PRESET_STANDARD, RAMP_PRESET_FAST, RAMP_PRESET_CUSTOM,
]
RAMP_PRESET_LABELS: dict[str, str] = {
    RAMP_PRESET_GENTLE: "Gentle (~30 min)",
    RAMP_PRESET_STANDARD: "Standard (~15 min)",
    RAMP_PRESET_FAST: "Fast (~5 min)",
    RAMP_PRESET_CUSTOM: "Custom",
}
# Fixed durations for the named presets; "custom" instead uses the existing
# CONF_SUNRISE_RAMP_MIN number value.
RAMP_PRESET_MINUTES: dict[str, float] = {
    RAMP_PRESET_GENTLE: 30.0,
    RAMP_PRESET_STANDARD: 15.0,
    RAMP_PRESET_FAST: 5.0,
}
DEFAULT_RAMP_PRESET: str = RAMP_PRESET_STANDARD

# ── DLI estimation fallback (used only when no CONF_DLI_SENSOR is mapped) ────
CONF_LIGHT_WATTAGE_W: str = "light_wattage_w"
DEFAULT_LIGHT_WATTAGE_W: float = 600.0
CONF_LIGHT_EFFICACY_UMOL_PER_J: str = "light_efficacy_umol_per_j"

# ── DLI target alerting ───────────────────────────────────────────────────────
# Compares the day's accumulated actual DLI (real sensor if mapped, else the
# estimate above — never the supplemental light's contribution, see
# CONF_ZONE2_SUPPLEMENTAL_LIGHT below) against the active stage's
# target_dli_mol (STAGE_DAYNIGHT_DEFAULTS) at the lights-off transition.
CONF_DLI_ALERT_THRESHOLD_PCT: str = "dli_alert_threshold_pct"
DEFAULT_DLI_ALERT_THRESHOLD_PCT: float = 20.0

# ── Supplemental Lighting (independent of Main Lighting above) ──────────────
# A second, distinct light — UV, far-red, etc. — with its own entity mapping
# and its own scheduling mode. Deliberately excluded from DLI estimation
# (_estimate_ppfd only ever reflects the main grow light): supplemental
# fixtures' spectral characteristics don't fit the main-canopy efficacy
# assumptions, so folding them in would reduce estimate accuracy, not
# improve it. This is intentional — do not "fix" it later.
CONF_ZONE2_SUPPLEMENTAL_LIGHT: str = "zone2_supplemental_light"
# Reuses LIGHT_TYPE_OPTIONS/LIGHT_TYPE_LABELS — a supplemental fixture can
# legitimately be HID-class (e.g. an older UV bulb on a ballast), so the same
# hot-restrike lockout must be able to apply to it.
CONF_SUPPLEMENTAL_LIGHT_TYPE: str = "supplemental_light_type"

CONF_SUPPLEMENTAL_MODE: str = "supplemental_mode"
SUPPLEMENTAL_MODE_SYNCED: str = "synced"
SUPPLEMENTAL_MODE_TARGETED: str = "targeted"
SUPPLEMENTAL_MODE_OPTIONS: list[str] = [SUPPLEMENTAL_MODE_SYNCED, SUPPLEMENTAL_MODE_TARGETED]
SUPPLEMENTAL_MODE_LABELS: dict[str, str] = {
    SUPPLEMENTAL_MODE_SYNCED: "Synced with Main Light",
    SUPPLEMENTAL_MODE_TARGETED: "Targeted (stage-specific schedule)",
}
DEFAULT_SUPPLEMENTAL_MODE: str = SUPPLEMENTAL_MODE_SYNCED

# Targeted mode only — fully decoupled from the main light's schedule.
# Empty stage list by default: nothing selected means the light stays off.
CONF_SUPPLEMENTAL_TARGET_STAGES: str = "supplemental_target_stages"
CONF_SUPPLEMENTAL_ON_TIME: str = "supplemental_on_time"
DEFAULT_SUPPLEMENTAL_ON_TIME: str = "12:00"
CONF_SUPPLEMENTAL_DURATION_HOURS: str = "supplemental_duration_hours"
DEFAULT_SUPPLEMENTAL_DURATION_HOURS: float = 2.0

# ── Drying zone fixed targets ────────────────────────────────────────────────
DRYING_TARGET_TEMP_C: float = 15.5   # Fixed 60/60 drying profile target temp
DRYING_TARGET_RH_PCT: float = 60.0   # Fixed 60/60 drying profile target RH
DRYING_CYCLE_EXHAUST_PCT: float = 25.0  # Gentle cyclic exhaust for drying zone

# ── Zone 2 drying-stage airflow strategy ─────────────────────────────────────
# Applies to Zone 2's OWN exhaust/circulation whenever current_stage ==
# STAGE_DRYING, regardless of whether a separate dedicated Drying Room is
# also configured — Zone 2's airflow strategy during Drying must always be
# gentle, never the normal VPD-driven bang-bang/PID logic (see
# ClimateEngine._control_exhaust).
CONF_DRYING_EXHAUST_MIN_PCT: str = "drying_exhaust_min_pct"
# Higher than a typical grow-stage floor (DEFAULT_EXHAUST_MIN_PCT=10) — a
# guaranteed baseline air exchange during cure is a mold-prevention measure,
# not a comfort setting.
DEFAULT_DRYING_EXHAUST_MIN_PCT: int = 20

CONF_DRYING_HUMIDITY_CEILING_PCT: str = "drying_humidity_ceiling_pct"
DEFAULT_DRYING_HUMIDITY_CEILING_PCT: float = 68.0
# Minutes drying RH must sustain above the ceiling before the hard override
# engages — reuses the same dwell-timer pattern as saturation/chronic-drift
# detection, to avoid a single noisy reading forcing a false override.
DRYING_HUMIDITY_CEILING_DWELL_MIN: float = 10.0

CONF_DRYING_AIRFLOW_MODE: str = "drying_airflow_mode"
DRYING_AIRFLOW_CONSTANT: str = "constant"
DRYING_AIRFLOW_CYCLIC: str = "cyclic"
DRYING_AIRFLOW_MODE_OPTIONS: list[str] = [DRYING_AIRFLOW_CONSTANT, DRYING_AIRFLOW_CYCLIC]
DRYING_AIRFLOW_MODE_LABELS: dict[str, str] = {
    DRYING_AIRFLOW_CONSTANT: "Constant — gentle, steady airflow throughout the dry",
    DRYING_AIRFLOW_CYCLIC: (
        "Cyclic — alternates airflow on and off at set intervals, some "
        "growers prefer this to prevent one consistent air current from "
        "drying part of the canopy faster than the rest"
    ),
}
# Defaults to constant for every install so behavior never silently changes
# for anyone already relying on the existing fixed-percentage approach.
DEFAULT_DRYING_AIRFLOW_MODE: str = DRYING_AIRFLOW_CONSTANT

CONF_DRYING_CYCLE_ON_MIN: str = "drying_cycle_on_min"
DEFAULT_DRYING_CYCLE_ON_MIN: float = 15.0
CONF_DRYING_CYCLE_OFF_MIN: str = "drying_cycle_off_min"
DEFAULT_DRYING_CYCLE_OFF_MIN: float = 15.0

# ── Safety defaults ───────────────────────────────────────────────────────────
DEFAULT_HEATER_CUTOFF_C: float = 26.0
DEFAULT_THERMAL_RUNAWAY_C: float = 32.0
DEFAULT_ANTI_SHORT_CYCLE_MIN: int = 3
DEFAULT_LEAF_TEMP_OFFSET_C: float = -2.5
DEFAULT_EXHAUST_MIN_PCT: int = 10
DEFAULT_SENSOR_DROPOUT_MIN: int = 30
DEFAULT_EXHAUST_SAFE_FLOOR_PCT: int = 30
DEFAULT_VPD_TARGET_KPA: float = 1.0
DEFAULT_TEMP_SETPOINT_C: float = 24.0
DEFAULT_RH_SETPOINT_PCT: float = 65.0
DEFAULT_SUNRISE_RAMP_MIN: int = 20
DEFAULT_FAN_SPEED_PCT: int = 50
DEFAULT_FAN_VARIANCE_PCT: int = 20
DEFAULT_LIGHT_INTENSITY_PCT: int = 100
DEFAULT_BACKUP_HEATER_THRESHOLD_C: float = 5.0

# Stratification thresholds
STRATIFICATION_TEMP_DELTA_C: float = 2.0
STRATIFICATION_RH_DELTA_PCT: float = 8.0
LIGHTS_OFF_PURGE_DURATION_MIN: int = 30
FEEDFORWARD_PRECONDITIONING_MIN: int = 40  # midpoint of 30–45 min window

# Sensor rolling median buffer size
SENSOR_MEDIAN_BUFFER_SIZE: int = 3

# ── Coordinator data namespaces ───────────────────────────────────────────────
NS_CLIMATE: str = "climate"
NS_LIGHTING: str = "lighting"
NS_ENERGY: str = "energy"
NS_FERTIGATION: str = "fertigation"  # Phase 2 stub

# ── Config Entry keys ─────────────────────────────────────────────────────────

# Topology & primary canopy sensor pair (REQUIRED in old flow; now in options)
CONF_TOPOLOGY: str = "topology"
CONF_PRIMARY_TEMP_SENSOR: str = "primary_temp_sensor"
CONF_PRIMARY_HUMIDITY_SENSOR: str = "primary_humidity_sensor"

# ── Module enable flags (derived from topology at setup; user-editable in options) ───
# True when the Conditioning Room zone and tab should be active
CONF_ENABLE_CONDITIONING_ROOM: str = "enable_conditioning_room"
# True when the Drying Environment zone and tab should be active
CONF_ENABLE_DRYING_ENVIRONMENT: str = "enable_drying_environment"

# ── Sensor calibration offsets (per-zone, native hardware drift correction) ───
CONF_PRIMARY_TEMP_OFFSET: str = "primary_temp_offset"
CONF_PRIMARY_HUMIDITY_OFFSET: str = "primary_humidity_offset"
CONF_LUNG_TEMP_OFFSET: str = "lung_temp_offset"
CONF_LUNG_HUMIDITY_OFFSET: str = "lung_humidity_offset"
CONF_UPPER_TEMP_OFFSET: str = "upper_temp_offset"
CONF_UPPER_HUMIDITY_OFFSET: str = "upper_humidity_offset"
CONF_MID_TEMP_OFFSET: str = "mid_temp_offset"
CONF_MID_HUMIDITY_OFFSET: str = "mid_humidity_offset"
CONF_LOWER_TEMP_OFFSET: str = "lower_temp_offset"
CONF_LOWER_HUMIDITY_OFFSET: str = "lower_humidity_offset"
CONF_DRYING_TEMP_OFFSET: str = "drying_temp_offset"
CONF_DRYING_HUMIDITY_OFFSET: str = "drying_humidity_offset"

# ── Zone dimension & plant metadata ──────────────────────────────────────────
CONF_ZONE2_WIDTH_M: str = "zone2_width_m"
CONF_ZONE2_DEPTH_M: str = "zone2_depth_m"
CONF_ZONE2_HEIGHT_M: str = "zone2_height_m"
CONF_ZONE2_PLANT_COUNT: str = "zone2_plant_count"

# ── Safety interlock ceilings ─────────────────────────────────────────────────
CONF_SAFETY_HIGH_TEMP_C: str = "safety_high_temp_c"
CONF_SAFETY_LOW_TEMP_C: str = "safety_low_temp_c"
CONF_SAFETY_HIGH_RH_PCT: str = "safety_high_rh_pct"
CONF_SAFETY_LOW_RH_PCT: str = "safety_low_rh_pct"
CONF_SENSOR_DROPOUT_MIN: str = "sensor_dropout_min"

# Safety defaults
DEFAULT_SAFETY_HIGH_TEMP_C: float = 32.0
DEFAULT_SAFETY_LOW_TEMP_C: float = 15.0
DEFAULT_SAFETY_HIGH_RH_PCT: float = 85.0
DEFAULT_SAFETY_LOW_RH_PCT: float = 30.0
DEFAULT_SENSOR_DROPOUT_MIN_CFG: int = 30

# ── Zone display names (user-customisable) ────────────────────────────────────
CONF_ZONE1_NAME: str = "zone1_name"
CONF_ZONE2_NAME: str = "zone2_name"
CONF_DRYING_ZONE_NAME: str = "drying_zone_name"
CONF_DRYING_ENABLED: str = "drying_enabled"

# Default zone display names
DEFAULT_ZONE1_NAME: str = "Primary Grow Space 1"
DEFAULT_ZONE2_NAME: str = "Conditioning Room"
DEFAULT_DRYING_ZONE_NAME: str = "Drying Room"

# Zone 1 — Lung Room sensor pair (optional)
CONF_LUNG_TEMP_SENSOR: str = "lung_temp_sensor"
CONF_LUNG_HUMIDITY_SENSOR: str = "lung_humidity_sensor"

# Zone 2 — Additional canopy sensor pairs (all optional)
CONF_UPPER_CANOPY_TEMP_SENSOR: str = "upper_canopy_temp_sensor"
CONF_UPPER_CANOPY_HUMIDITY_SENSOR: str = "upper_canopy_humidity_sensor"
CONF_MID_CANOPY_TEMP_SENSOR: str = "mid_canopy_temp_sensor"
CONF_MID_CANOPY_HUMIDITY_SENSOR: str = "mid_canopy_humidity_sensor"
CONF_LOWER_CANOPY_TEMP_SENSOR: str = "lower_canopy_temp_sensor"
CONF_LOWER_CANOPY_HUMIDITY_SENSOR: str = "lower_canopy_humidity_sensor"

# Independent sensor/fan layer toggles — sensor placement and fan placement
# are separate hardware decisions and must never be assumed to move
# together. Upper canopy has no toggle for either — it's the mandatory
# primary layer for both. All default True so existing installs see no
# change on upgrade.
CONF_MID_CANOPY_SENSOR_ENABLED: str = "mid_canopy_sensor_enabled"
CONF_LOWER_CANOPY_SENSOR_ENABLED: str = "lower_canopy_sensor_enabled"
CONF_MID_CANOPY_FAN_ENABLED: str = "mid_canopy_fan_enabled"
CONF_LOWER_CANOPY_FAN_ENABLED: str = "lower_canopy_fan_enabled"

# Optional outdoor weather entity for feedforward MPC. Global — configurable
# and used regardless of topology (Zone 2/Primary Grow Space always exists).
CONF_OUTDOOR_WEATHER_ENTITY: str = "outdoor_weather_entity"

# Optional local weather station entity — a ground-truth override for
# *current* conditions (temperature/humidity) only. The forecast entity
# above still drives outlook/feedforward regardless of whether this is set;
# same override precedence as a canopy sensor tier (prefer the more direct
# local reading over the broader area forecast entity's "current" reading).
CONF_LOCAL_WEATHER_STATION_ENTITY: str = "local_weather_station_entity"

# Exhaust
CONF_EXHAUST_FAN: str = "exhaust_fan"

# Zone 1 = Conditioning Room (Lung Room). Zone 2 = Primary Grow Space (Tent/Cultivation).
# ── Zone 1 appliances (all Optional → None) ───────────────────────────────────
CONF_ZONE1_HEATER: str = "zone1_heater"
CONF_ZONE1_AC: str = "zone1_ac"
# When True the zone1_ac entity is a reverse-cycle heat pump — drives heat+cool via hvac_mode
CONF_ZONE1_IS_REVERSE_CYCLE: str = "zone1_is_reverse_cycle"
CONF_ZONE1_HUMIDIFIER: str = "zone1_humidifier"
CONF_ZONE1_DEHUMIDIFIER: str = "zone1_dehumidifier"
# Zone 1 secondary / backup heater staged on low outdoor temp — optional
# When is_reverse_cycle=True the main heater entity BECOMES the backup heater
CONF_ZONE1_BACKUP_HEATER: str = "zone1_backup_heater"
# Outside air temperature threshold (°C) below which backup heater may stage on
CONF_ZONE1_BACKUP_HEATER_THRESHOLD_C: str = "zone1_backup_heater_threshold_c"
# Legacy key kept for backward-compat (separate climate entity)
CONF_ZONE1_REVERSE_CYCLE: str = "zone1_reverse_cycle"

# v1.5.2 Part 2: Conditioning Room's own Humidity Setpoint — a genuine,
# adjustable target its dehumidifier (and humidifier, if mapped) is
# actually driven against, via its own dedicated RH sensor. Conditioning
# Room has no stage concept the way Primary Grow Space does, so this is a
# single flat constant, not a per-stage value.
CONF_ZONE1_RH_SETPOINT: str = "zone1_rh_setpoint"
DEFAULT_ZONE1_RH_SETPOINT_PCT: float = 55.0
# Fixed bang-bang deadband (°%RH) for Conditioning Room's humidity control —
# a reasonable constant, matching the pattern used elsewhere in this app
# for a value that doesn't need to be user-adjustable (e.g. TEMP_DEADBAND_C).
ZONE1_RH_DEADBAND_PCT: float = 3.0

# ── Zone 2 appliances (all Optional → None) ───────────────────────────────────
CONF_ZONE2_HEATER: str = "zone2_heater"
CONF_ZONE2_AC: str = "zone2_ac"
# When True the zone2_ac entity is a reverse-cycle heat pump
CONF_ZONE2_IS_REVERSE_CYCLE: str = "zone2_is_reverse_cycle"
CONF_ZONE2_HUMIDIFIER: str = "zone2_humidifier"
CONF_ZONE2_DEHUMIDIFIER: str = "zone2_dehumidifier"
# Legacy key kept for backward-compat
CONF_ZONE2_REVERSE_CYCLE: str = "zone2_reverse_cycle"

# ── Drying Zone hardware mapping (all optional → None) ───────────────────────
CONF_DRYING_TEMP_SENSOR: str = "drying_temp_sensor"
CONF_DRYING_HUMIDITY_SENSOR: str = "drying_humidity_sensor"
CONF_DRYING_EXHAUST_FAN: str = "drying_exhaust_fan"
CONF_DRYING_CIRCULATION_FAN: str = "drying_circulation_fan"
CONF_DRYING_DEHUMIDIFIER: str = "drying_dehumidifier"
CONF_DRYING_AC: str = "drying_ac"
CONF_DRYING_IS_REVERSE_CYCLE: str = "drying_is_reverse_cycle"
CONF_DRYING_HEATER: str = "drying_heater"
CONF_DRYING_LIGHT: str = "drying_light"

# ── Drying zone lock (Phase 8) ────────────────────────────────────────────────
CONF_DRYING_CUSTOM_UNLOCKED: str = "drying_custom_unlocked"
DEFAULT_DRYING_CUSTOM_UNLOCKED: bool = False

# Fixed cure-profile values used when drying zone is locked
DRYING_LOCKED_TEMP_C: float = 15.5
DRYING_LOCKED_RH_PCT: float = 60.0

# Fan matrix — lists of up to 4 entity IDs or None per slot
CONF_UPPER_FANS: str = "upper_fans"
CONF_MID_FANS: str = "mid_fans"
CONF_LOWER_FANS: str = "lower_fans"
CONF_FAN_CONTROL_MODE: str = "fan_control_mode"
CONF_BREEZE_ENABLED: str = "breeze_enabled"
CONF_BREEZE_VARIANCE: str = "breeze_variance"

# Lighting
CONF_ZONE2_GROW_LIGHT: str = "zone2_grow_light"
CONF_ZONE2_LIGHT_TYPE: str = "zone2_light_type"
CONF_LIGHT_DIMMABLE: str = "light_dimmable"
CONF_SUNRISE_RAMP_MIN: str = "sunrise_ramp_min"
CONF_DLI_SENSOR: str = "dli_sensor"
CONF_GROW_CAMERA: str = "grow_camera"

# Daily automated time-lapse still, captured via CONF_GROW_CAMERA if mapped.
# Value is either the literal "solar_noon" (default — a consistent clock
# time that tracks the actual local solar noon day to day) or a fixed
# "HH:MM" 24-hour local time string.
CONF_TIMELAPSE_CAPTURE_TIME: str = "timelapse_capture_time"
DEFAULT_TIMELAPSE_CAPTURE_TIME: str = "solar_noon"

# Control algorithm & safety parameters
CONF_CONTROL_ALGORITHM: str = "control_algorithm"
CONF_HEATER_CUTOFF_C: str = "heater_cutoff_c"
CONF_THERMAL_RUNAWAY_C: str = "thermal_runaway_c"
CONF_ANTI_SHORT_CYCLE_MIN: str = "anti_short_cycle_min"
CONF_LEAF_TEMP_OFFSET_C: str = "leaf_temp_offset_c"
CONF_EXHAUST_MIN_PCT: str = "exhaust_min_pct"

# Energy
CONF_ELECTRICITY_RATE: str = "electricity_rate"

# Stage management
CONF_PROGRESSION_MODE: str = "progression_mode"
CONF_STAGE_START_DATE: str = "stage_start_date"
CONF_SMOOTH_GLIDES: str = "smooth_glides"
CONF_RECIPE_FILE: str = "recipe_file"

# ── Entity unique ID suffixes ─────────────────────────────────────────────────
SENSOR_UPPER_CANOPY_TEMP: str = "upper_canopy_temp"
SENSOR_UPPER_CANOPY_RH: str = "upper_canopy_rh"
SENSOR_MID_CANOPY_TEMP: str = "mid_canopy_temp"
SENSOR_MID_CANOPY_RH: str = "mid_canopy_rh"
SENSOR_LOWER_CANOPY_TEMP: str = "lower_canopy_temp"
SENSOR_LOWER_CANOPY_RH: str = "lower_canopy_rh"
SENSOR_LUNG_TEMP: str = "lung_temp"
SENSOR_LUNG_RH: str = "lung_rh"
SENSOR_LEAF_VPD: str = "leaf_vpd"
SENSOR_UPPER_ENTHALPY: str = "upper_enthalpy"
SENSOR_LUNG_ENTHALPY: str = "lung_enthalpy"
SENSOR_EXHAUST_SPEED: str = "exhaust_speed"
SENSOR_DLI_TODAY: str = "dli_today"
SENSOR_CYCLE_COST: str = "cycle_cost"
SENSOR_CYCLE_KWH: str = "cycle_kwh"
SENSOR_GROW_STAGE: str = "grow_stage"
SENSOR_STAGE_DAY: str = "stage_day"

SWITCH_SMOOTH_GLIDES: str = "smooth_glides"
SWITCH_BREEZE_UPPER: str = "breeze_upper"
SWITCH_BREEZE_MID: str = "breeze_mid"
SWITCH_BREEZE_LOWER: str = "breeze_lower"
SWITCH_DLI_EXTENSION: str = "dli_extension"

NUMBER_VPD_TARGET: str = "vpd_target"
NUMBER_TEMP_SETPOINT: str = "temp_setpoint"
NUMBER_RH_SETPOINT: str = "rh_setpoint"
NUMBER_HEATER_CUTOFF: str = "heater_cutoff"
NUMBER_THERMAL_RUNAWAY: str = "thermal_runaway"
NUMBER_ANTI_SHORT_CYCLE: str = "anti_short_cycle"
NUMBER_EXHAUST_MIN_PCT: str = "exhaust_min_pct"
NUMBER_LEAF_TEMP_OFFSET: str = "leaf_temp_offset"
NUMBER_UPPER_FAN_SPEED: str = "upper_fan_speed"
NUMBER_MID_FAN_SPEED: str = "mid_fan_speed"
NUMBER_LOWER_FAN_SPEED: str = "lower_fan_speed"
NUMBER_UPPER_FAN_VARIANCE: str = "upper_fan_variance"
NUMBER_MID_FAN_VARIANCE: str = "mid_fan_variance"
NUMBER_LOWER_FAN_VARIANCE: str = "lower_fan_variance"
NUMBER_LIGHT_INTENSITY: str = "light_intensity"
NUMBER_SUNRISE_RAMP_MIN: str = "sunrise_ramp_min"
NUMBER_ELECTRICITY_RATE: str = "electricity_rate"
# Safety Interlocks (Part 1) — previously editable only via the Options
# Flow wizard, with no live number entity to match heater_cutoff/
# thermal_runaway's already-working pattern (initial value from Options
# Flow at setup, ongoing tuning via the live entity afterward — both write
# the same config key, so neither path conflicts with the other).
NUMBER_SAFETY_HIGH_TEMP: str = "safety_high_temp"
NUMBER_SAFETY_LOW_TEMP: str = "safety_low_temp"
NUMBER_SAFETY_HIGH_RH: str = "safety_high_rh"
NUMBER_SAFETY_LOW_RH: str = "safety_low_rh"
NUMBER_SENSOR_DROPOUT_MIN: str = "sensor_dropout_min"
# v1.5.2 Part 2: Conditioning Room's own genuine, adjustable Humidity
# Setpoint — previously nonexistent, which is why its dehumidifier was
# wrongly driven by Primary Grow Space's leaf_vpd instead. No stage
# concept the way Primary Grow Space has, so one constant target is
# correct — not a per-stage value, and not part of the Temporary Override
# system either (that system exists for day/night-differentiated values;
# this one isn't).
NUMBER_ZONE1_RH_SETPOINT: str = "zone1_rh_setpoint"

SELECT_TOPOLOGY: str = "topology"
SELECT_TENT_MODE: str = "tent_mode"

# Tent mode: whether Helix drives the Primary Grow Space (tent) gear. In
# monitor-only mode every tent actuator (Zone 2 climate gear, exhaust, grow
# and supplemental lights, tent fans/breeze) is left alone and the tent's
# sensors are only watched (alerts, no actions). Switchable at any time.
CONF_TENT_MODE: str = "tent_mode"
TENT_MODE_FULL: str = "full_control"
TENT_MODE_MONITOR: str = "monitor_only"
TENT_MODE_OPTIONS: list[str] = [TENT_MODE_FULL, TENT_MODE_MONITOR]
TENT_MODE_LABELS: dict[str, str] = {
    TENT_MODE_FULL: "Full control",
    TENT_MODE_MONITOR: "Monitor only",
}
SELECT_GROW_STAGE: str = "grow_stage"
SELECT_PROGRESSION_MODE: str = "progression_mode"
SELECT_CONTROL_ALGORITHM: str = "control_algorithm"
SELECT_UPPER_FAN_CONTROL: str = "upper_fan_control"
SELECT_MID_FAN_CONTROL: str = "mid_fan_control"
SELECT_LOWER_FAN_CONTROL: str = "lower_fan_control"
SELECT_LIGHT_TYPE: str = "light_type"

# ── Energy / Tariff ───────────────────────────────────────────────────────────
TARIFF_ANYTIME: str = "anytime"
TARIFF_DUAL: str = "dual"
TARIFF_TRIPLE: str = "triple"
TARIFF_OPTIONS: list[str] = [TARIFF_ANYTIME, TARIFF_DUAL, TARIFF_TRIPLE]

CONF_TARIFF_MODE: str = "tariff_mode"
CONF_TARIFF_ANYTIME: str = "tariff_anytime"           # $/kWh — always rate
CONF_TARIFF_PEAK: str = "tariff_peak"                 # $/kWh — peak window
CONF_TARIFF_SHOULDER: str = "tariff_shoulder"         # $/kWh — shoulder window
CONF_TARIFF_OFFPEAK: str = "tariff_offpeak"           # $/kWh — off-peak
CONF_TARIFF_PEAK_START: str = "tariff_peak_start"     # "HH:MM" 24-hour string
CONF_TARIFF_PEAK_END: str = "tariff_peak_end"
CONF_TARIFF_SHOULDER_START: str = "tariff_shoulder_start"
CONF_TARIFF_SHOULDER_END: str = "tariff_shoulder_end"

CONF_HARVEST_VALUE_PER_OZ: str = "harvest_value_per_oz"

# Entity selector value: a notify.* service name (e.g. "notify.mobile_app_iphone")
CONF_NOTIFY_TARGET: str = "notify_target"

DEFAULT_TARIFF_MODE: str = TARIFF_ANYTIME
DEFAULT_TARIFF_ANYTIME: float = 0.28
DEFAULT_TARIFF_PEAK: float = 0.45
DEFAULT_TARIFF_SHOULDER: float = 0.30
DEFAULT_TARIFF_OFFPEAK: float = 0.15
DEFAULT_TARIFF_PEAK_START: str = "07:00"
DEFAULT_TARIFF_PEAK_END: str = "21:00"
DEFAULT_TARIFF_SHOULDER_START: str = "07:00"
DEFAULT_TARIFF_SHOULDER_END: str = "10:00"
DEFAULT_HARVEST_VALUE: float = 300.0

# EM sensor slot keys — expanded in schema, collapsed to list on save
# Pattern identical to upper/mid/lower fan slot keys
CONF_EM_ZONE1_S1: str = "em_zone1_s1"
CONF_EM_ZONE1_S2: str = "em_zone1_s2"
CONF_EM_ZONE1_S3: str = "em_zone1_s3"
CONF_EM_ZONE1_S4: str = "em_zone1_s4"
CONF_EM_ZONE2_S1: str = "em_zone2_s1"
CONF_EM_ZONE2_S2: str = "em_zone2_s2"
CONF_EM_ZONE2_S3: str = "em_zone2_s3"
CONF_EM_ZONE2_S4: str = "em_zone2_s4"
CONF_EM_DRYING_S1: str = "em_drying_s1"
CONF_EM_DRYING_S2: str = "em_drying_s2"
CONF_EM_DRYING_S3: str = "em_drying_s3"
CONF_EM_DRYING_S4: str = "em_drying_s4"
CONF_EM_GLOBAL_S1: str = "em_global_s1"
CONF_EM_GLOBAL_S2: str = "em_global_s2"
CONF_EM_GLOBAL_S3: str = "em_global_s3"
CONF_EM_GLOBAL_S4: str = "em_global_s4"

# Collapsed list keys (stored in options after save)
CONF_EM_ZONE1_SENSORS: str = "em_zone1_sensors"
CONF_EM_ZONE2_SENSORS: str = "em_zone2_sensors"
CONF_EM_DRYING_SENSORS: str = "em_drying_sensors"
CONF_EM_GLOBAL_SENSORS: str = "em_global_sensors"

# Per-zone EM monitoring enable/disable — default True so existing installs
# see no change on upgrade. Global/Infrastructure has no toggle: it is
# always shown and always included in the aggregate total, per its own
# explicit requirement.
CONF_EM_ZONE1_ENABLED: str = "em_zone1_enabled"
CONF_EM_ZONE2_ENABLED: str = "em_zone2_enabled"
CONF_EM_DRYING_ENABLED: str = "em_drying_enabled"
DEFAULT_EM_ZONE_ENABLED: bool = True

# ── Water / Nitrogen baseline ─────────────────────────────────────────────────
CONF_WATER_BASELINE_EC: str = "water_baseline_ec"
DEFAULT_WATER_BASELINE_EC: float = 0.0
NITROGEN_WATCH_EC_THRESHOLD: float = 0.1
NITROGEN_WATCH_STAGES: list[str] = [STAGE_EARLY_VEG, STAGE_LATE_VEG]

# ── Light leak detection ──────────────────────────────────────────────────────
CONF_LIGHT_LEAK_PPFD: str = "light_leak_threshold_ppfd"
CONF_LIGHT_LEAK_TRIGGER_MIN: str = "light_leak_trigger_min"
DEFAULT_LIGHT_LEAK_PPFD: float = 1.0
DEFAULT_LIGHT_LEAK_MIN: int = 2

# ── HA Persistent notification IDs ───────────────────────────────────────────
NOTIFICATION_LIGHT_LEAK: str = "helix_light_leak"
NOTIFICATION_BASE_SIEGE: str = "helix_base_siege"

# ── WebSocket command names (frontend → backend) ──────────────────────────────
WS_CMD_JOURNAL_GET: str = "helix_cultivate/journal/get"
WS_CMD_JOURNAL_ADD: str = "helix_cultivate/journal/add_entry"
WS_CMD_JOURNAL_MAINTENANCE: str = "helix_cultivate/journal/mark_maintenance"
WS_CMD_JOURNAL_IPM: str = "helix_cultivate/journal/add_ipm"

# ── Whitelist for ws_update_zone_devices WebSocket command ───────────────────
# Prevents arbitrary key injection into config entry options.
ALL_VALID_ZONE_DEVICE_KEYS: frozenset[str] = frozenset({
    # Zone 2 — Primary Grow Space
    CONF_PRIMARY_TEMP_SENSOR,
    CONF_PRIMARY_HUMIDITY_SENSOR,
    CONF_UPPER_CANOPY_TEMP_SENSOR,
    CONF_UPPER_CANOPY_HUMIDITY_SENSOR,
    CONF_MID_CANOPY_TEMP_SENSOR,
    CONF_MID_CANOPY_HUMIDITY_SENSOR,
    CONF_LOWER_CANOPY_TEMP_SENSOR,
    CONF_LOWER_CANOPY_HUMIDITY_SENSOR,
    CONF_EXHAUST_FAN,
    CONF_ZONE2_HEATER,
    CONF_ZONE2_AC,
    CONF_ZONE2_IS_REVERSE_CYCLE,
    CONF_ZONE2_HUMIDIFIER,
    CONF_ZONE2_DEHUMIDIFIER,
    CONF_ZONE2_GROW_LIGHT,
    CONF_ZONE2_SUPPLEMENTAL_LIGHT,
    CONF_DLI_SENSOR,
    CONF_GROW_CAMERA,
    CONF_OUTDOOR_WEATHER_ENTITY,
    CONF_LOCAL_WEATHER_STATION_ENTITY,
    # Canopy circulation fan mapping (Part 3) — each a list of up to 4 fan
    # entity IDs (None for unset slots), same list already written by the
    # native Options Flow's Fan Matrix step and consumed by
    # coordinator._get_tier_fans()/_apply_fan_speed_to_tier(); previously
    # absent from this whitelist, so the gear-icon hardware form had no way
    # to write them at all.
    CONF_UPPER_FANS,
    CONF_MID_FANS,
    CONF_LOWER_FANS,
    # Zone 1 — Conditioning Room
    CONF_LUNG_TEMP_SENSOR,
    CONF_LUNG_HUMIDITY_SENSOR,
    CONF_ZONE1_HEATER,
    CONF_ZONE1_AC,
    CONF_ZONE1_IS_REVERSE_CYCLE,
    CONF_ZONE1_HUMIDIFIER,
    CONF_ZONE1_DEHUMIDIFIER,
    CONF_ZONE1_BACKUP_HEATER,
    # Drying Zone
    CONF_DRYING_TEMP_SENSOR,
    CONF_DRYING_HUMIDITY_SENSOR,
    CONF_DRYING_EXHAUST_FAN,
    CONF_DRYING_CIRCULATION_FAN,
    CONF_DRYING_DEHUMIDIFIER,
    CONF_DRYING_AC,
    CONF_DRYING_IS_REVERSE_CYCLE,
    CONF_DRYING_HEATER,
    CONF_DRYING_LIGHT,
    # Energy monitoring — 4 sensor slots per zone (individual keys, not the
    # collapsed *_SENSORS lists the Options Flow also writes — the gear icon
    # only ever reads/writes these, so coordinator._accumulate_energy() sums
    # from them directly rather than the collapsed lists).
    CONF_EM_ZONE1_S1, CONF_EM_ZONE1_S2, CONF_EM_ZONE1_S3, CONF_EM_ZONE1_S4,
    CONF_EM_ZONE2_S1, CONF_EM_ZONE2_S2, CONF_EM_ZONE2_S3, CONF_EM_ZONE2_S4,
    CONF_EM_DRYING_S1, CONF_EM_DRYING_S2, CONF_EM_DRYING_S3, CONF_EM_DRYING_S4,
    CONF_EM_GLOBAL_S1, CONF_EM_GLOBAL_S2, CONF_EM_GLOBAL_S3, CONF_EM_GLOBAL_S4,
})

# ── 3.1: High-temperature graduated light dimming ────────────────────────────
# Soft intermediate step below the existing hard thermal-runaway cutoff
# (DEFAULT_THERMAL_RUNAWAY_C, 32.0°C, which already forces the light fully
# off) — same "soft margin before hard cutoff" pattern as the thermal purge
# exhaust ramp (THERMAL_PURGE_MARGIN_C, climate_engine.py).
CONF_LIGHT_HIGH_TEMP_DIM_C: str = "light_high_temp_dim_c"
DEFAULT_LIGHT_HIGH_TEMP_DIM_C: float = 29.0
LIGHT_HIGH_TEMP_DIM_PCT: float = 50.0

# ── 3.2: Canopy wind sweep ────────────────────────────────────────────────────
# Off by default so nothing changes for existing installs. Growing-stage
# only — must never activate during Drying, where the gentle-cyclic/constant
# airflow strategy (CONF_DRYING_AIRFLOW_MODE) takes exclusive priority.
CONF_WIND_SWEEP_ENABLED: str = "wind_sweep_enabled"
DEFAULT_WIND_SWEEP_ENABLED: bool = False
WIND_SWEEP_INTERVAL_MIN: float = 3.0   # minutes each tier holds the boosted turn
WIND_SWEEP_BOOST_PCT: float = 100.0    # the currently-swept tier's speed
WIND_SWEEP_REST_PCT: float = 40.0      # every other enabled tier's speed meanwhile

# ── 3.3: Dew point / condensation prediction ─────────────────────────────────
# Hard override — "always wins", same pattern as thermal runaway and the
# drying humidity-ceiling override. Targets the actual physical mechanism
# behind botrytis/powdery mildew (free surface moisture from condensation),
# not a general humidity threshold: the gap between leaf temperature and the
# calculated dew point narrowing means the leaf surface itself is at risk of
# condensing moisture out of the air.
CONF_DEW_POINT_MARGIN_C: str = "dew_point_margin_c"
DEFAULT_DEW_POINT_MARGIN_C: float = 2.0
# Sustained-dwell requirement before engaging, same dwell-timer pattern as
# the drying humidity-ceiling override (DRYING_HUMIDITY_CEILING_DWELL_MIN) —
# a single noisy reading must not force the override.
DEW_POINT_OVERRIDE_DWELL_MIN: float = 10.0

# ── 3.4: Predictive pre-heating before scheduled lights-off ─────────────────
CONF_PREHEAT_LEAD_MIN: str = "preheat_lead_min"
DEFAULT_PREHEAT_LEAD_MIN: float = 15.0
# Applied as an extra bias on top of the existing VPD-assist bias mechanism
# (VPD_ASSIST_MAX_BIAS_C in climate_engine.py) so the existing bang-bang/PID
# heat demand logic naturally decides to heat, rather than a second,
# separate override path.
PREHEAT_BIAS_C: float = 2.0

# ── 3.5: Stage-progression heads-up warnings ─────────────────────────────────
# Purely informational/advisory reminders for manual grower action — Helix
# Cultivate does not perform any of these transitions automatically.
CONF_STAGE_WARNING_LEAD_DAYS: str = "stage_warning_lead_days"
DEFAULT_STAGE_WARNING_LEAD_DAYS: int = 3
# Keyed by the stage being approached (i.e. STAGE_SEQUENCE[current_idx + 1]).
STAGE_TRANSITION_TIPS: dict[str, str] = {
    STAGE_SEEDLING: (
        "Begin gradually removing any humidity dome/cover so seedlings "
        "acclimate before Seedling stage's lower-humidity target takes effect."
    ),
    STAGE_EARLY_VEG: (
        "Check pot sizing — plan a transplant up if roots are already "
        "circling before Early Veg's faster growth kicks in."
    ),
    STAGE_LATE_VEG: (
        "Consider a nutrient step-up and confirm trellis/support structure "
        "is in place before Late Veg's canopy growth accelerates."
    ),
    STAGE_STRETCH: (
        "Check trellis/SCROG netting height and spacing, and consider a "
        "final defoliation pass — both are much harder once Stretch's "
        "growth spurt fills in the canopy."
    ),
    STAGE_PEAK_FLOWER: (
        "Confirm bloom nutrients are dialled in and any support stakes/ties "
        "are ready for heavier flower weight."
    ),
    STAGE_RIPENING: (
        "Start planning flush timing (if used) and harvest logistics — "
        "drying space, trim schedule, curing jars."
    ),
    STAGE_DRYING: (
        "Confirm the drying space is clean, dark, and holding steady "
        "temperature/humidity before chop day."
    ),
}

# ── Environmental Learning System (v1.4.0 Parts 7-10) ────────────────────────
# Opt-in, advanced layer — off by default for every install. When off: zero
# background logging, zero scheduled tests, zero influence on control, and
# the entire Settings tab is absent (not greyed out).
CONF_THERMAL_LEARNING_ENABLED: str = "thermal_learning_enabled"
DEFAULT_THERMAL_LEARNING_ENABLED: bool = False

# Two visible states — Learning runs for a fixed, configurable duration
# (independent of cycle_state/occupancy, since this must work with no grow
# happening at all) then graduates to Active unconditionally. The model
# keeps refitting indefinitely after graduating — it never "locks."
LEARNING_STATE_LEARNING: str = "learning"
LEARNING_STATE_ACTIVE: str = "active"
CONF_LEARNING_STATE: str = "thermal_learning_state"
CONF_LEARNING_STARTED_AT: str = "thermal_learning_started_at"
CONF_LEARNING_DURATION_DAYS: str = "thermal_learning_duration_days"
DEFAULT_LEARNING_DURATION_DAYS: int = 18  # within the ticket's 2-3 week default range

# Shadow Mode (v1.6.0 Part 5.1) — while on, the regression keeps learning and
# predicting every tick but never touches a real setpoint; a grower can watch
# what it would have done before trusting it. Defaults on whenever
# Environmental Learning is first enabled (see LearningEngine.ensure_started).
CONF_LEARNING_SHADOW_MODE: str = "learning_shadow_mode"
DEFAULT_LEARNING_SHADOW_MODE: bool = True

# Conditioning Room's generic weather-feedforward setpoint pre-compensation
# (v1.6.0 Part 5.2) — the mechanism get_confidence_blended_bias was always
# intended to plug into. Reuses the same outdoor-forecast machinery as the
# exhaust fan's _feedforward_adjustment, scaled to a small °C setpoint bias
# instead of an exhaust percentage.
WEATHER_FEEDFORWARD_BIAS_SCALE: float = 0.2
WEATHER_FEEDFORWARD_BIAS_MAX_C: float = 1.5

# Weather-event log (v1.6.0 Part 7) — edge-triggered on a threshold crossing
# (fires once when a condition becomes true, not again until it clears and
# re-triggers), so a sustained forecast condition never spams duplicate
# entries every tick. 50% is the conventional "more likely than not"
# precipitation threshold; 5°C is a materially HVAC-relevant forecast swing
# — both plain, defensible defaults, refinable later.
WEATHER_EVENT_PRECIP_THRESHOLD_PCT: float = 50.0
WEATHER_EVENT_TEMP_SWING_C: float = 5.0

# Confidence-weighted blending (7.3) — a condition bucket needs at least
# this many independent observations before the learned model's influence
# reaches full weight; below that, weight scales linearly with sample count
# so a first-ever extreme event can't be treated as confidently-known.
LEARNING_CONFIDENT_SAMPLE_COUNT: int = 20

# Deep Calibration (7.4) — deliberately cuts an actuator's control for a
# bounded window and logs free decay. Duration is randomised within this
# range per run (varied thermal-loss conditions across runs build a richer
# dataset than always testing at the same duration).
DEEP_CALIBRATION_MIN_MIN: float = 20.0
DEEP_CALIBRATION_MAX_MIN: float = 40.0

# Live Actuator Response Testing (7.4) — nudges a thermostat-controlled
# zone's setpoint by this amount to measure time-to-target, staying well
# within the existing safety envelope.
LIVE_TEST_SETPOINT_NUDGE_C: float = 1.0
# Cap on how long a setpoint-nudge test waits for the zone to reach target
# before giving up and recording whatever was observed — a real fault
# (stuck actuator, sensor dropout) must not hang a test indefinitely.
LIVE_TEST_MAX_WAIT_MIN: float = 30.0

# Passive logging (7.5) — hourly aggregation, matching journal_store.py's
# Store-based persistence pattern (see learning_store.py).
LEARNING_LOG_INTERVAL_MIN: float = 60.0

# Optional InfluxDB (or InfluxDB-line-protocol-compatible, e.g.
# VictoriaMetrics) export (8.2) — off by default, best-effort, one-way
# mirror. Never a dependency of the core learning system.
CONF_LEARNING_EXPORT_ENABLED: str = "thermal_learning_export_enabled"
CONF_LEARNING_EXPORT_URL: str = "thermal_learning_export_url"
DEFAULT_LEARNING_EXPORT_ENABLED: bool = False

# ── v1.4.1 Part 1.2: Midea `follow_me` wiring ────────────────────────────────
# ESPHome's `platform: midea` climate component exposes a `midea_ac.follow_me`
# service that feeds the unit an external ambient reading so its own onboard
# regulation works from accurate data — this does NOT correct what the
# entity's own current_temperature attribute reports back (a confirmed
# ESPHome limitation), so Helix Cultivate must still never read that
# attribute for its own control decisions, exactly as everywhere else. Only
# re-sent when the dedicated sensor's reading has moved meaningfully, to
# avoid spamming the service every tick. Best-effort, quiet failure — most
# installs won't have this exact hardware, and that must never surface as an
# actuator dropout or any other alert.
FOLLOW_ME_MIN_DELTA_C: float = 0.3

# ── v1.4.1 Part 2: autonomous Live Actuator Response Testing scheduling ─────
# No fixed rigid schedule — a sensible default cadence per zone, more
# frequent while still building the model (Learning), less frequent once
# graduated (Active), matching how passive logging already just happens in
# the background rather than needing a person to trigger it.
LIVE_ACTUATOR_TEST_INTERVAL_LEARNING_HOURS: float = 6.0
LIVE_ACTUATOR_TEST_INTERVAL_ACTIVE_HOURS: float = 24.0
# How close a thermostat-controlled zone's dedicated sensor must read to the
# nudged target before the test is considered to have "reached it" and can
# finish early, rather than always waiting out the full LIVE_TEST_MAX_WAIT_MIN.
LIVE_TEST_REACHED_TOLERANCE_C: float = 0.3

# ── v1.4.1 Part 4: fitted multi-variable regression ─────────────────────────
# A zone needs at least this many (post-upgrade, fully-populated) hourly log
# rows before a fit is attempted at all — below this, even a "successful"
# least-squares solve would be so underdetermined it's not trustworthy.
MIN_REGRESSION_SAMPLES: int = 15
# Approximate one-sided z-value for a ~90% prediction interval — used
# instead of an exact Student's-t quantile (which would need scipy) since
# this is deliberately an inspectable approximation, not a claim of formal
# statistical precision.
REGRESSION_CONFIDENCE_Z: float = 1.645
# Prediction-interval half-width (°C) at or beyond which confidence is
# treated as fully zero — wider than this, the interval is too uncertain to
# usefully inform even a small setpoint bias.
REGRESSION_PI_SATURATION_C: float = 3.0
