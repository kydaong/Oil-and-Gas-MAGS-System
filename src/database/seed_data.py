"""
Seeds MAGS_Demo with demo-quality NGL Recovery plant data.
Equipment tags reference ADNOC PFD MP02-0741-00-PFD-203673/203674.
Safe to re-run — clears existing rows before inserting.
"""

from datetime import datetime, date, timedelta
import random
from connection import get_connection

random.seed(42)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _rand_date(start: date, days: int) -> date:
    return start + timedelta(days=random.randint(0, days))


def _rand_dt(start: datetime, hours: int) -> datetime:
    return start + timedelta(hours=random.uniform(0, hours))


def truncate(cursor, tables: list[str]):
    # Disable FK checks not needed (no FK constraints), just delete in reverse order
    for t in reversed(tables):
        cursor.execute(f"DELETE FROM {t}")


# ---------------------------------------------------------------------------
# Equipment Master
# ---------------------------------------------------------------------------

EQUIPMENT = [
    # tag, type, description, manufacturer, model, criticality, design_press(barg), design_temp(degC), unit_area, process_unit
    # Rotating Equipment
    ("0741-EC-301",  "Turbo Expander/Recompressor", "Turbo Expander/Recompressor - Expander: 410.983 Nm3/h, Compressor: 510.993 Nm3/h",
     "Baker Hughes", "TA-series", "Critical", 85.0, 40.0, "NGL Recovery", "Process"),
    ("0741-C-302",   "Centrifugal Compressor", "Recycle Gas Compressor - Rated Power: 1800 kW, Rated Flow: 57100 Nm3/h",
     "MAN Energy Solutions", "RG25-20", "Critical", 82.0, 120.0, "NGL Recovery", "Process"),
    ("0741-P-303A",  "Centrifugal Pump", "NGL Product Pump A - Rated Flow: 244 m3/h",
     "Flowserve", "DVSH 200-300", "Critical", 55.0, 40.0, "NGL Recovery", "Process"),
    ("0741-P-303B",  "Centrifugal Pump", "NGL Product Pump B (Standby) - Rated Flow: 244 m3/h",
     "Flowserve", "DVSH 200-300", "Critical", 55.0, 40.0, "NGL Recovery", "Process"),

    #Vessels / Columns
    ("0741-V-302",   "Pressure Vessel", "Cold Feed Gas Separator - 2450mm ID x 8250mm T/T",
     "Hanwha", "V-302", "High", 80.0, 10.0, "NGL Recovery", "Process"),
    ("0741-V-303",   "Pressure Vessel", "Expander Separator - 2450mm ID x 7950mm T/T",
     "Hanwha", "V-303", "Critical", 40.0, -100.0, "NGL Recovery", "Process"),
    ("0741-V-304",   "Distillation Column", "Demethaniser Column - 3810/3353mm ID x 51702mm T/T",
     "Nooter Eriksen", "DC-304", "Critical", 38.0, -120.0, "NGL Recovery", "Process"),
    ("0741-V-306",   "Pressure Vessel", "Condensate Drum - 900mm ID x 1600mm T/T",
     "Hanwha", "V-306", "Medium", 38.0, 40.0, "NGL Recovery", "Process"),

    # Heat Exchangers
    ("0741-E-301",   "Heat Exchanger", "Dry Feed Gas / Residue Gas Exchanger",
     "Chart Industries", "PFHE-301", "High", 85.0, 50.0, "NGL Recovery", "Process"),
    ("0741-E-302",   "Heat Exchanger", "Demethaniser Upper Side Reboiler - Duty: 2.8 Gcal/h",
     "Chart Industries", "PFHE-302", "High", 42.0, 20.0, "NGL Recovery", "Process"),
    ("0741-E-303",   "Heat Exchanger", "Cold Feed Gas / Residue Gas Exchanger - Duty: 5.5 Gcal/h",
     "Chart Industries", "PFHE-303", "High", 85.0, -80.0, "NGL Recovery", "Process"),
    ("0741-E-304",   "Heat Exchanger", "Dry Gas Chiller - Duty: 3.61 Gcal/h",
     "Chart Industries", "PFHE-304", "High", 82.0, -30.0, "NGL Recovery", "Process"),
    ("0741-E-305",   "Heat Exchanger", "Demethaniser Subcooler - Duty: 9.05 Gcal/h",
     "Chart Industries", "PFHE-305", "Critical", 42.0, -120.0, "NGL Recovery", "Process"),
    ("0741-E-306",   "Heat Exchanger", "Demethaniser Lower Side Reboiler - Duty: 3.1 Gcal/h",
     "Chart Industries", "PFHE-306", "High", 42.0, -50.0, "NGL Recovery", "Process"),
    ("0741-E-307",   "Heat Exchanger", "Demethaniser Reboiler - Duty: 8.13 Gcal/h",
     "Alfa Laval", "M30-M", "High", 42.0, 80.0, "NGL Recovery", "Process"),
    ("0741-E-311",   "Heat Exchanger", "Demethaniser Bottoms Cooler - Duty: 2.77 Gcal/h",
     "Alfa Laval", "M15-M", "Medium", 42.0, 60.0, "NGL Recovery", "Process"),
    ("0741-E-312",   "Heat Exchanger", "Recycle Gas Compressor Aftercooler - Duty: 1.12 Gcal/h",
     "SWEP", "B120H", "High", 85.0, 120.0, "NGL Recovery", "Process"),
    ("0741-E-313",   "Heat Exchanger", "Recycle Gas Chiller - Duty: 0.86 Gcal/h",
     "Chart Industries", "PFHE-313", "High", 82.0, -30.0, "NGL Recovery", "Process"),

    #Filters
    ("0741-F-103A",  "Filter", "Dry Gas / Mercury Adsorber Filter A",
     "Pall", "HC-8900", "High", 82.0, 50.0, "NGL Recovery", "Process"),
    ("0741-F-103B",  "Filter", "Dry Gas / Mercury Adsorber Filter B",
     "Pall", "HC-8900", "High", 82.0, 50.0, "NGL Recovery", "Process"),
    ("0741-F-103C",  "Filter", "Dry Gas / Mercury Adsorber Filter C",
     "Pall", "HC-8900", "High", 82.0, 50.0, "NGL Recovery", "Process"),
]

def seed_equipment(cursor):
    cursor.execute("DELETE FROM Equipment_Master")
    for row in EQUIPMENT:
        tag, etype, desc, mfr, model, crit, dp, dt, unit, proc = row
        cursor.execute("""
            INSERT INTO Equipment_Master (
                EquipmentTag, EquipmentType, Description, Manufacturer, Model,
                Criticality, DesignPressure, DesignPressureUnit,
                DesignTemperature, DesignTemperatureUnit,
                UnitArea, ProcessUnit, OperationalStatus,
                InstallDate, LastInspectionDate, NextInspectionDate
            ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
        """, (
            tag, etype, desc, mfr, model, crit,
            dp, "barg" if dp else None,
            dt, "degC",
            unit, proc, "Running",
            _rand_date(date(2018, 1, 1), 365 * 3),
            _rand_date(date(2023, 1, 1), 365),
            _rand_date(date(2025, 6, 1), 365),
        ))
    print(f"  Seeded Equipment_Master: {len(EQUIPMENT)} rows")


# ---------------------------------------------------------------------------
# DCS Historian  (last 48h of readings, one tag per key process point)
# ---------------------------------------------------------------------------

DCS_TAGS = [
    # tag_name, equip_tag, tag_type, desc, current_val, unit, ll, lo, hi, hh, design, nom_min, nom_max
    # Cold Feed Gas Separator 0741-V-302
    ("0741-PI-302",    "0741-V-302", "Pressure",    "Cold Feed Gas Separator Pressure",      72.5,  "barg",  50.0, 55.0, 78.0, 80.0, 75.0, 65.0, 77.0),
    ("0741-TI-302",    "0741-V-302", "Temperature", "Cold Feed Gas Separator Temperature",   -18.0, "degC", -40.0,-35.0, 10.0, 15.0, -20.0,-30.0, -10.0),
    ("0741-LI-302",    "0741-V-302", "Level",       "Cold Feed Gas Separator Level",          52.0,  "%",    10.0, 20.0, 80.0, 90.0,  50.0, 30.0,  70.0),
    # Expander Separator 0741-V-303
    ("0741-PI-303",    "0741-V-303", "Pressure",    "Expander Separator Pressure",            36.5,  "barg",  20.0, 25.0, 40.0, 42.0, 38.0, 30.0, 39.0),
    ("0741-TI-303",    "0741-V-303", "Temperature", "Expander Separator Temperature",        -95.0, "degC",-115.0,-110.0,-70.0,-65.0, -95.0,-105.0,-80.0),
    ("0741-LI-303",    "0741-V-303", "Level",       "Expander Separator Level",               45.0,  "%",    10.0, 20.0, 80.0, 90.0,  50.0, 30.0,  70.0),
    # Demethaniser Column 0741-V-304
    ("0741-PI-304",    "0741-V-304", "Pressure",    "Demethaniser Column Pressure",           34.8,  "barg",  20.0, 25.0, 37.0, 38.0, 35.0, 30.0, 36.5),
    ("0741-TI-304-T",  "0741-V-304", "Temperature", "Demethaniser Top Temperature",         -112.0, "degC",-125.0,-120.0,-95.0,-90.0,-110.0,-118.0,-100.0),
    ("0741-TI-304-B",  "0741-V-304", "Temperature", "Demethaniser Bottom Temperature",       -18.0, "degC", -40.0,-35.0, 10.0, 15.0, -20.0,-30.0, -10.0),
    ("0741-LI-304",    "0741-V-304", "Level",       "Demethaniser Sump Level",                48.0,  "%",    10.0, 20.0, 80.0, 90.0,  50.0, 30.0,  70.0),
    # Turbo Expander 0741-EC-301
    ("0741-PI-EC301-D","0741-EC-301","Pressure",    "Expander Discharge Pressure",            35.2,  "barg",  20.0, 25.0, 40.0, 42.0, 37.0, 30.0, 39.0),
    ("0741-TI-EC301-D","0741-EC-301","Temperature", "Expander Discharge Temperature",        -96.0, "degC",-115.0,-110.0,-70.0,-65.0, -95.0,-105.0,-80.0),
    ("0741-SI-EC301",  "0741-EC-301","Speed",       "Expander/Recompressor Speed",          18200.0, "rpm", 8000.0,10000.0,20000.0,20500.0,18000.0,15000.0,19500.0),
    ("0741-VI-EC301",  "0741-EC-301","Vibration",   "Expander Bearing Vibration",              3.8,  "mm/s",  0.5, 1.0, 7.1, 11.2, 4.5, 1.0, 5.0),
    # Recycle Gas Compressor 0741-C-302
    ("0741-PI-C302-D", "0741-C-302", "Pressure",    "Recycle Gas Compressor Discharge Pressure", 78.5, "barg", 40.0, 50.0, 82.0, 84.0, 80.0, 70.0, 81.0),
    ("0741-TI-C302-D", "0741-C-302", "Temperature", "Recycle Gas Compressor Discharge Temp",  112.0, "degC",  50.0, 60.0,125.0,130.0,115.0,100.0,120.0),
    ("0741-SI-C302",   "0741-C-302", "Speed",       "Recycle Gas Compressor Speed",          9800.0, "rpm", 4000.0,5000.0,11000.0,11500.0,10000.0,8000.0,10500.0),
    ("0741-VI-C302",   "0741-C-302", "Vibration",   "Recycle Compressor Bearing Vibration",    4.2,  "mm/s",  0.5, 1.0, 7.1, 11.2, 5.0, 1.0, 5.5),
    # NGL Pump 0741-P-303A
    ("0741-FI-P303A",  "0741-P-303A","Flow",        "NGL Pump A Discharge Flow",             238.0,  "m3/h", 50.0, 80.0,260.0,270.0,244.0,180.0,250.0),
    ("0741-PI-P303A",  "0741-P-303A","Pressure",    "NGL Pump A Discharge Pressure",          48.5,  "barg",  20.0, 25.0, 55.0, 58.0, 50.0, 40.0, 53.0),
    ("0741-VI-P303A",  "0741-P-303A","Vibration",   "NGL Pump A Drive End Vibration",          2.8,  "mm/s",  0.5, 1.0, 7.1, 11.2, 4.5, 1.0, 4.5),
    ("0741-TI-BRG-P303A","0741-P-303A","Temperature","NGL Pump A Bearing Temperature",        62.0,  "degC",  20.0,30.0, 90.0, 95.0, 65.0, 45.0, 75.0),
]

def seed_dcs(cursor):
    cursor.execute("DELETE FROM DCS_Historian")
    now = datetime.now()
    rows = 0
    for tag in DCS_TAGS:
        name, etag, ttype, desc, base_val, unit, ll, lo, hi, hh, design, nmin, nmax = tag
        for h in range(48):
            ts = now - timedelta(hours=48 - h)
            val = base_val + random.uniform(-base_val * 0.05, base_val * 0.05)
            alarm = "NORMAL"
            if val < ll: alarm = "LL"
            elif val < lo: alarm = "LO"
            elif val > hh: alarm = "HH"
            elif val > hi: alarm = "HI"
            cursor.execute("""
                INSERT INTO DCS_Historian (
                    TagName, EquipmentTag, TagType, Description,
                    CurrentValue, Unit, Timestamp,
                    LowLowLimit, LowLimit, HighLimit, HighHighLimit,
                    DesignValue, NormalOperatingMin, NormalOperatingMax,
                    AlarmStatus, Quality
                ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
            """, (name, etag, ttype, desc, round(val, 2), unit, ts,
                  ll, lo, hi, hh, design, nmin, nmax, alarm, "Good"))
            rows += 1
    print(f"  Seeded DCS_Historian: {rows} rows")


# ---------------------------------------------------------------------------
# Vibration Data  (last 90 days, pumps and compressors)
# ---------------------------------------------------------------------------

ROTATING = ["0741-EC-301", "0741-C-302", "0741-P-303A", "0741-P-303B"]

def seed_vibration(cursor):
    cursor.execute("DELETE FROM Vibration_Data")
    now = datetime.now()
    rows = 0
    for tag in ROTATING:
        base = 3.5 if tag.startswith("P") else 4.0
        for day in range(90):
            ts = now - timedelta(days=90 - day)
            overall = base + day * 0.012 + random.uniform(-0.3, 0.3)
            zone = "A" if overall < 2.3 else ("B" if overall < 4.5 else ("C" if overall < 7.1 else "D"))
            cursor.execute("""
                INSERT INTO Vibration_Data (
                    EquipmentTag, MeasurementDate,
                    VibrationOverall, VibrationUnit, MeasurementLocation,
                    ISO10816Zone, Peak1X, Peak2X, Peak3X,
                    BPFO_Amplitude, BPFI_Amplitude, Trend,
                    BearingTempDE, BearingTempNDE, AnalystNotes
                ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
            """, (
                tag, ts,
                round(overall, 2), "mm/s", "Drive End",
                zone,
                round(overall * 0.7 + random.uniform(-0.2, 0.2), 2),
                round(overall * 0.3 + random.uniform(-0.1, 0.1), 2),
                round(overall * 0.15 + random.uniform(-0.05, 0.05), 2),
                round(random.uniform(0.05, 0.4), 3),
                round(random.uniform(0.03, 0.3), 3),
                "INCREASING" if day > 60 else "STABLE",
                round(65 + day * 0.05 + random.uniform(-2, 2), 1),
                round(62 + day * 0.04 + random.uniform(-2, 2), 1),
                "Routine monthly check" if day % 30 == 0 else None,
            ))
            rows += 1
    print(f"  Seeded Vibration_Data: {rows} rows")


# ---------------------------------------------------------------------------
# Maintenance Records
# ---------------------------------------------------------------------------

MAINT_RECORDS = [
    ("0741-P-303A", "WO-2024-001", "Corrective", "Mechanical seal replacement", "Seal failure - NGL product leakage",
     "Wear due to dry running during startup purge", "Replace mechanical seal and flush suction piping",
     "2024-02-10", "2024-02-11", 14.0, 8.0, 3200.00, "Flowserve seal kit P/N FSS-4210", None, 0.0, "No"),
    ("0741-C-302", "WO-2024-015", "Preventive", "8000hr recycle gas compressor inspection", None, None,
     "Inspect impeller, dry gas seals, bearings, lube oil system per OEM schedule",
     "2024-05-01", "2024-05-04", 72.0, 36.0, 28000.00, "Bearing set, DGS cartridge, seal gas filter", "MAN Energy Field Services", 0.0, "No"),
    ("0741-V-304", "WO-2024-022", "Corrective", "Demethaniser tray damage repair - stages 18-20", "Process flooding - high differential pressure",
     "Liquid entrainment from expander separator during startup", "Replace damaged valve trays, inspect downcomers and weirs",
     "2024-07-15", "2024-07-19", 96.0, 48.0, 35000.00, "12x valve trays, 2x downcomers", "Nooter Eriksen Field Services", 320.0, "No"),
    ("0741-P-303B", "WO-2024-031", "Predictive", "Impeller replacement - vibration trending toward ISO Zone C", "Elevated 1x vibration at 5.8 mm/s",
     "Impeller wear ring erosion due to NGL liquid flashing", "Replace impeller and wear rings, laser align to <0.05mm TIR",
     "2024-09-05", "2024-09-06", 20.0, 12.0, 8500.00, "Flowserve impeller kit", None, 0.0, "No"),
    ("0741-EC-301", "WO-2024-044", "Preventive", "Annual expander/recompressor minor inspection", None, None,
     "Check expander nozzles, recompressor inlet guide vanes, bearing clearances, dry gas seal performance",
     "2024-11-10", "2024-11-13", 60.0, 32.0, 45000.00, "Nozzle inspection kit, bearing gauges", "Baker Hughes Field Services", 0.0, "No"),
    ("0741-E-304", "WO-2024-052", "Preventive", "Dry Gas Chiller PFHE inspection and cleaning", None, None,
     "Hydroblast plate pack, inspect for fouling and stress corrosion cracking at -30 degC service",
     "2024-12-01", "2024-12-03", 40.0, 20.0, 12000.00, "Gasket kit", "Chart Industries Field Services", 0.0, "No"),
]

def seed_maintenance(cursor):
    cursor.execute("DELETE FROM Maintenance_Records")
    for r in MAINT_RECORDS:
        cursor.execute("""
            INSERT INTO Maintenance_Records (
                EquipmentTag, WorkOrderNumber, MaintenanceType,
                WorkDescription, FailureMode, RootCause, CorrectiveAction,
                StartDate, CompletionDate, DowntimeHours,
                LaborHours, Cost, SparesUsed, Contractor,
                ProductionLoss, SafetyIncident
            ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
        """, r)
    print(f"  Seeded Maintenance_Records: {len(MAINT_RECORDS)} rows")


# ---------------------------------------------------------------------------
# Work Orders (open/planned)
# ---------------------------------------------------------------------------

WORK_ORDERS = [
    ("WO-2025-001", "0741-P-303A", "Open", "High", "2025-06-20", "2025-06-21", "2025-06-22", 16.0,
     "Replace mechanical seal - vibration at 6.2 mm/s trending toward ISO Zone C alert",
     "Flowserve seal kit P/N FSS-4210", "1x Rotating equipment technician",
     "PTW, Line isolation, N2 purge", "Nil - standby 0741-P-303B available", "Low",
     None, "Machinery Engineer", "Supervisor X", "2025-06-18"),
    ("WO-2025-005", "0741-EC-301", "Planned", "High", "2025-07-15", "2025-07-25", "2025-08-05", 240.0,
     "Major expander/recompressor overhaul - 24000hr interval: impeller, DGS, bearings, nozzles",
     "Full OEM overhaul kit from Baker Hughes", "Baker Hughes Field Services (4 techs + OEM specialist)",
     "PTW, Hot work, Confined space, N2 atmosphere", "Plant derate to 80% - recycle via 0741-C-302 only",
     "High", "OEM kit lead time 16 weeks - order immediately", "Process Engineer", "Plant Manager", "2025-06-10"),
    ("WO-2025-009", "0741-V-303", "Planned", "Medium", "2025-08-01", "2025-08-03", "2025-08-05", 48.0,
     "Expander Separator internal inspection - corrosion and cryogenic embrittlement survey per RBI schedule",
     "UT thickness gauges (rental), borescope", "1x Inspector + 1x Safety technician",
     "PTW, Vessel entry, Gas free cert, Cold work only", "Shutdown expander train, feed via cold separator bypass",
     "Medium", None, "Reliability Engineer", "Supervisor X", "2025-06-15"),
    ("WO-2025-012", "0741-V-304", "Planned", "Medium", "2025-09-01", "2025-09-10", "2025-09-15", 120.0,
     "Demethaniser column internal inspection - tray audit, weld inspection at cryogenic service sections",
     "UT equipment, tray inspection tools", "2x Inspectors, 1x Safety tech, 1x Process engineer",
     "PTW, Vessel entry, Gas free cert, Cryogenic PPE mandatory",
     "Full plant shutdown required - coordinate with turnaround", "Critical",
     "Coordinate with 0741-EC-301 overhaul WO-2025-005", "Reliability Engineer", "Plant Manager", "2025-06-20"),
]

def seed_work_orders(cursor):
    cursor.execute("DELETE FROM Work_Orders")
    for r in WORK_ORDERS:
        wo, tag, status, priority, created, plan_start, plan_end, est_dur, scope, spares, resources, permits, impact, risk, breakin, reqby, approvedby, appdate = r
        cursor.execute("""
            INSERT INTO Work_Orders (
                WorkOrderNumber, EquipmentTag, Status, Priority,
                CreatedDate, PlannedStartDate, PlannedEndDate, EstimatedDuration,
                WorkScope, RequiredSpares, RequiredResources, RequiredPermits,
                ProductionImpact, SafetyRisk, BreakInWindow,
                RequestedBy, ApprovedBy, ApprovalDate
            ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
        """, (wo, tag, status, priority, created, plan_start, plan_end, est_dur,
              scope, spares, resources, permits, impact, risk, breakin, reqby, approvedby, appdate))
    print(f"  Seeded Work_Orders: {len(WORK_ORDERS)} rows")


# ---------------------------------------------------------------------------
# Alarms Log  (last 7 days)
# ---------------------------------------------------------------------------

ALARM_EVENTS = [
    ("0741-PI-303",     "0741-V-303", "Process Hi",    "Expander Separator pressure high",                   40.8, 40.0, "barg",  "High",   "Operator A", "Reduced expander inlet flow", False, False, True),
    ("0741-VI-EC301",   "0741-EC-301","Vibration Hi",  "Expander/Recompressor bearing vibration high",        7.5,  7.1,  "mm/s",  "High",   "Operator B", "Notified machinery engineer, monitor closely", False, False, True),
    ("0741-TI-304-B",   "0741-V-304", "Process Hi",    "Demethaniser bottom temperature high",               -14.0,-18.0, "degC",  "Medium", "Operator A", "Reduced reboiler steam duty", False, False, False),
    ("0741-FI-P303A",   "0741-P-303A","Process Lo",    "NGL Pump A discharge flow low - possible cavitation", 72.0, 80.0, "m3/h",  "High",   "Operator C", "Checked NPSH, reduced flow setpoint", False, False, True),
    ("0741-PI-C302-D",  "0741-C-302", "Process Hi",    "Recycle Gas Compressor discharge pressure high",      82.5, 82.0, "barg",  "High",   "Operator B", "Reduced compressor speed setpoint", True,  False, True),
    ("0741-TI-EC301-D", "0741-EC-301","Process Lo Lo", "Expander discharge temperature low-low - cryogenic risk", -113.0, -110.0, "degC", "Critical", "Operator A", "Emergency: initiated warm-up procedure", False, False, True),
]

def seed_alarms(cursor):
    cursor.execute("DELETE FROM Alarms_Log")
    now = datetime.now()
    rows = 0
    for i, ev in enumerate(ALARM_EVENTS):
        tag, etag, atype, desc, val, limit, unit, priority, ack_by, notes, chatter, stale, first_out = ev
        alarm_time = now - timedelta(hours=random.randint(2, 160))
        ack_time = alarm_time + timedelta(minutes=random.randint(3, 25))
        clear_time = ack_time + timedelta(minutes=random.randint(10, 120))
        duration = int((clear_time - alarm_time).total_seconds() / 60)
        cursor.execute("""
            INSERT INTO Alarms_Log (
                TagName, EquipmentTag, AlarmType, AlarmDescription,
                AlarmTime, AcknowledgeTime, ClearTime, AlarmDuration,
                AlarmValue, AlarmLimit, Unit, Priority,
                AcknowledgedBy, OperatorNotes,
                Chattering, Stale, FirstOut
            ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
        """, (tag, etag, atype, desc, alarm_time, ack_time, clear_time, duration,
              val, limit, unit, priority, ack_by, notes, chatter, stale, first_out))
        rows += 1
    print(f"  Seeded Alarms_Log: {rows} rows")


# ---------------------------------------------------------------------------
# Inspection Records
# ---------------------------------------------------------------------------

INSPECTIONS = [
    ("0741-V-303", "2024-03-15", "UT Thickness Survey - Cryogenic Service", "Shell TML-1 (Bottom Head)",
     16.0, 15.6, 13.5, 0.05, 18.0,
     None, None, "Medium", "Low", "Low",
     "No action required - corrosion rate within acceptable limits. Re-inspect in 18 months.",
     "2025-09-15", "Inspector A", "IR-2024-031"),
    ("0741-V-304", "2024-06-10", "Internal Visual + UT - Cryogenic Column", "Shell Course 3 (Cryogenic Zone)",
     20.0, 19.1, 17.0, 0.11, 16.4,
     "Minor weld toe cracking at tray support ring - possible cryogenic fatigue", "Minor",
     "Medium", "Medium", "Medium",
     "Monitor crack progression; re-inspect in 6 months; evaluate fitness for service per API 579",
     "2024-12-10", "Inspector B", "IR-2024-058"),
    ("0741-E-304", "2023-11-20", "External Visual + UT - PFHE Cryogenic Exchanger", "Inlet Nozzle N1",
     12.0, 11.2, 9.5, 0.18, 9.4,
     "CUI suspected under insulation at warm end nozzle", "Minor",
     "High", "Medium", "High",
     "Strip insulation at nozzle area, perform UT survey, apply CUI coating and reinstall insulation",
     "2024-11-20", "Inspector A", "IR-2023-112"),
    ("0741-V-302", "2024-09-01", "UT Thickness Survey", "Shell TML-2 (Mid Shell)",
     18.0, 17.8, 15.0, 0.04, 32.0,
     None, None, "Low", "Low", "Low",
     "Good condition - low corrosion rate. Extend inspection interval to 24 months.",
     "2026-09-01", "Inspector A", "IR-2024-089"),
]

def seed_inspections(cursor):
    cursor.execute("DELETE FROM Inspection_Records")
    for r in INSPECTIONS:
        tag, idate, itype, mpoint, nominal, measured, minThk, corrRate, remLife, defect, severity, consequence, likelihood, risk, action, nextDate, inspector, report = r
        cursor.execute("""
            INSERT INTO Inspection_Records (
                EquipmentTag, InspectionDate, InspectionType,
                MeasurementPoint, NominalThickness, MeasuredThickness,
                MinimumThickness, CorrosionRate, RemainingLife,
                DefectType, Severity,
                ConsequenceCategory, LikelihoodCategory, RiskLevel,
                RecommendedAction, NextInspectionDate,
                Inspector, InspectionReport
            ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
        """, (tag, idate, itype, mpoint, nominal, measured, minThk, corrRate, remLife,
              defect, severity, consequence, likelihood, risk, action, nextDate, inspector, report))
    print(f"  Seeded Inspection_Records: {len(INSPECTIONS)} rows")


# ---------------------------------------------------------------------------
# Spare Parts Inventory
# ---------------------------------------------------------------------------

SPARES = [
    ("SP-001", "Mechanical Seal Kit - 0741-P-303A/B",          "Centrifugal Pump",          "0741-P-303A,0741-P-303B", 2, 1, 2, 12, 3200.00, "USD", "Flowserve",               "Critical", "WH-A1", "Rotating Seal"),
    ("SP-002", "Dry Gas Seal Cartridge - 0741-C-302",           "Centrifugal Compressor",    "0741-C-302",              1, 1, 1, 20, 42000.00,"USD", "MAN Energy Solutions",    "Critical", "WH-A2", "Seal"),
    ("SP-003", "Radial Bearing Set - 0741-EC-301",              "Turbo Expander",            "0741-EC-301",             1, 1, 1, 24, 28000.00,"USD", "Baker Hughes",            "Critical", "WH-A3", "Bearing"),
    ("SP-004", "Expander Nozzle Set - 0741-EC-301",             "Turbo Expander",            "0741-EC-301",             1, 1, 1, 26, 65000.00,"USD", "Baker Hughes",            "Critical", "WH-A3", "Rotating"),
    ("SP-005", "Valve Tray Set (12x) - 0741-V-304 Stages 18-22","Distillation Column",       "0741-V-304",              12, 6, 12, 22, 520.00, "USD", "Koch-Glitsch",            "High",     "WH-C1", "Internals"),
    ("SP-006", "Seal Gas Filter Element - 0741-C-302",          "Centrifugal Compressor",    "0741-C-302",              8, 4, 6, 6,  320.00,  "USD", "Pall",                    "High",     "WH-A2", "Filter"),
    ("SP-007", "Impeller - 0741-P-303A/B",                      "Centrifugal Pump",          "0741-P-303A,0741-P-303B", 1, 1, 1, 14, 9500.00, "USD", "Flowserve",               "High",     "WH-A1", "Rotating"),
    ("SP-008", "PFHE Gasket Kit - 0741-E-304",                  "Heat Exchanger",            "0741-E-304",              2, 1, 2, 10, 1800.00, "USD", "Chart Industries",        "High",     "WH-D1", "Gasket/Seal"),
    ("SP-009", "Lube Oil Filter Elements - 0741-C-302/EC-301",  "Compressor/Expander",       "0741-C-302,0741-EC-301",  12, 6, 8, 4, 180.00,  "USD", "Pall",                    "High",     "WH-A2", "Filter"),
    ("SP-010", "Thrust Bearing - 0741-EC-301",                  "Turbo Expander",            "0741-EC-301",             1, 1, 1, 26, 35000.00,"USD", "Baker Hughes",            "Critical", "WH-A3", "Bearing"),
]

def seed_spares(cursor):
    cursor.execute("DELETE FROM Spare_Parts_Inventory")
    for r in SPARES:
        pn, desc, etype, applicable, qty, minstock, reorder, lead, cost, currency, supplier, crit, loc, cat = r
        cursor.execute("""
            INSERT INTO Spare_Parts_Inventory (
                PartNumber, PartDescription, EquipmentType, ApplicableEquipment,
                QuantityOnHand, MinimumStock, ReorderPoint, LeadTimeDays,
                UnitCost, Currency, Supplier, Criticality,
                WarehouseLocation, PartCategory
            ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)
        """, (pn, desc, etype, applicable, qty, minstock, reorder, lead, cost, currency, supplier, crit, loc, cat))
    print(f"  Seeded Spare_Parts_Inventory: {len(SPARES)} rows")


# ---------------------------------------------------------------------------
# Production Schedule  (last 14 days)
# ---------------------------------------------------------------------------

def seed_production(cursor):
    cursor.execute("DELETE FROM Production_Schedule")
    today = date.today()
    rows = 0
    for d in range(14):
        day = today - timedelta(days=14 - d)
        for shift in ["Day", "Night"]:
            actual = 238.0 + random.uniform(-15, 10)
            cursor.execute("""
                INSERT INTO Production_Schedule (
                    Date, Shift, ProductName,
                    TargetProduction, ActualProduction, Unit,
                    FeedRate, FeedType,
                    SteamConsumption, PowerConsumption, CoolingWaterFlow, FuelGasConsumption,
                    UnitArea, OperatingRate,
                    PlannedShutdown, UnplannedShutdown, ShutdownReason
                ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
            """, (
                day, shift, "NGL Product (C2+)",
                244.0, round(actual, 1), "m3/h",
                round(actual * 18.5, 0), "Dehydrated Feed Gas (Nm3/h)",
                round(random.uniform(2.5, 3.5), 1),
                round(random.uniform(2200, 2800), 0),
                round(random.uniform(800, 1200), 0),
                round(random.uniform(0.8, 1.2), 2),
                "NGL Recovery Unit 0741", round(actual / 244.0 * 100, 1),
                False, False, None,
            ))
            rows += 1
    print(f"  Seeded Production_Schedule: {rows} rows")


# ---------------------------------------------------------------------------
# Calibration Records
# ---------------------------------------------------------------------------

CALIBRATIONS = [
    ("0741-FI-P303A",   "Coriolis Flow Meter",        "2024-09-01", "2025-09-01", 365,
     -0.15, 0.15, -0.12, 0.12, "%",    "Pass", 0.08, "ISO 17025 Lab Standard",    "CAL-2024-001", "Tech A", None),
    ("0741-PI-303",     "Pressure Transmitter",        "2024-06-15", "2025-06-15", 365,
     -0.25, 0.25, -0.20, 0.20, "%FS",  "Pass", 0.15, "Dead Weight Tester",        "CAL-2024-002", "Tech B", None),
    ("0741-TI-304-B",   "RTD - Cryogenic Service",     "2024-04-10", "2025-04-10", 365,
     -0.5,   0.5,  -0.4,  0.4, "degC", "Pass", 0.28, "NIST Traceable Cryogenic Reference", "CAL-2024-003", "Tech A", None),
    ("0741-VI-EC301",   "Vibration Transmitter",        "2024-02-01", "2025-02-01", 365,
     -0.3,   0.3,  -0.28, 0.28,"mm/s", "Pass", 0.12, "Calibration Shaker",        "CAL-2024-008", "Tech C", "Instrument Services Co"),
    ("0741-TI-EC301-D", "Thermocouple - Cryogenic",    "2024-05-01", "2025-05-01", 365,
     -0.6,   0.6,  -0.5,  0.5, "degC", "Pass", 0.22, "NIST Traceable Cryogenic Reference", "CAL-2024-015", "Tech A", None),
    ("0741-SI-EC301",   "Speed Transmitter",            "2024-07-01", "2025-07-01", 365,
     -10.0, 10.0,  -8.0,  8.0, "rpm",  "Pass", 5.0,  "Tachometer Calibrator",     "CAL-2024-022", "Tech B", None),
]

def seed_calibrations(cursor):
    cursor.execute("DELETE FROM Calibration_Records")
    for r in CALIBRATIONS:
        tag, itype, caldate, nextdate, interval_, afl, afu, all_, alu, unit, status, dev, standard, cert, tech, contractor = r
        cursor.execute("""
            INSERT INTO Calibration_Records (
                TagName, InstrumentType, CalibrationDate, NextCalibrationDate, CalibrationInterval,
                AsFoundLower, AsFoundUpper, AsLeftLower, AsLeftUpper, Unit,
                CalibrationStatus, DeviationPercent,
                CalibrationStandard, StandardCertNumber,
                Technician, Contractor
            ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
        """, (tag, itype, caldate, nextdate, interval_, afl, afu, all_, alu, unit,
              status, dev, standard, cert, tech, contractor))
    print(f"  Seeded Calibration_Records: {len(CALIBRATIONS)} rows")


# ---------------------------------------------------------------------------
# Lab Results
# ---------------------------------------------------------------------------

LAB_RESULTS = [
    # Feed gas quality into unit 0741
    ("0741-V-302", "Cold Feed Gas Separator Inlet",    "Gas",    "Dehydrated Feed Gas",   "H2S Content",   420.0, "ppm",   0.0, 500.0,  "Pass"),
    ("0741-V-302", "Cold Feed Gas Separator Inlet",    "Gas",    "Dehydrated Feed Gas",   "CO2 Content",     1.8, "mol%",  0.0,   3.0,  "Pass"),
    ("0741-V-302", "Cold Feed Gas Separator Inlet",    "Gas",    "Dehydrated Feed Gas",   "C3+ Content",     4.2, "mol%",  2.0,   8.0,  "Pass"),
    ("0741-V-302", "Cold Feed Gas Separator Inlet",    "Gas",    "Dehydrated Feed Gas",   "Water Dewpoint", -65.0, "degC",-80.0, -55.0,  "Pass"),
    # Demethaniser products
    ("0741-V-304", "Demethaniser Overhead",            "Gas",    "Residue Gas",           "C2+ Content",     3.1, "mol%",  0.0,   5.0,  "Pass"),
    ("0741-V-304", "Demethaniser Bottom",              "Liquid", "NGL Product",           "Methane Content", 0.9, "mol%",  0.0,   2.0,  "Pass"),
    ("0741-V-304", "Demethaniser Bottom",              "Liquid", "NGL Product",           "C3 Content",     28.5, "mol%", 20.0,  40.0,  "Pass"),
    # NGL pump discharge (product quality)
    ("0741-P-303A", "NGL Pump Discharge",             "Liquid", "NGL Product",           "Water Content",   62.0, "ppm",   0.0, 100.0,  "Pass"),
    ("0741-P-303A", "NGL Pump Discharge",             "Liquid", "NGL Product",           "H2S Content",    310.0, "ppm",   0.0, 500.0,  "Pass"),
    # Recycle gas compressor suction
    ("0741-C-302",  "Recycle Gas Compressor Suction", "Gas",    "Recycle Gas",           "H2S Content",    280.0, "ppm",   0.0, 500.0,  "Pass"),
    ("0741-C-302",  "Recycle Gas Compressor Suction", "Gas",    "Recycle Gas",           "C2 Content",      18.5, "mol%", 10.0,  30.0,  "Pass"),
]

def seed_lab_results(cursor):
    cursor.execute("DELETE FROM Lab_Results")
    now = datetime.now()
    rows = 0
    for r in LAB_RESULTS:
        tag, spoint, stype, stream, param, val, unit, smin, smax, result = r
        for d in range(7):
            sample_date = now - timedelta(days=7 - d)
            noisy_val = val + random.uniform(-val * 0.03, val * 0.03)
            cursor.execute("""
                INSERT INTO Lab_Results (
                    EquipmentTag, SamplePoint, SampleDate,
                    SampleType, StreamName,
                    Parameter, Value, Unit,
                    SpecMin, SpecMax, Result,
                    AnalysisMethod, Laboratory, Analyst
                ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)
            """, (tag, spoint, sample_date, stype, stream,
                  param, round(noisy_val, 3), unit, smin, smax, result,
                  "GC Analysis", "Onsite Lab", "Lab Tech A"))
            rows += 1
    print(f"  Seeded Lab_Results: {rows} rows")


# ---------------------------------------------------------------------------
# SIS Status
# ---------------------------------------------------------------------------

SIS_DATA = [
    ("0741-PSV-302",  "0741-V-302", "Cold Feed Gas Separator HIPPS",                   "SIL 2", "Isolate feed gas on high-high pressure - prevent overpressure of cryogenic separator",
     "2024-01-15", "2025-01-15", 365, "Healthy",  0.0012, "In Service", "IEC 61511"),
    ("0741-TSV-303",  "0741-V-303", "Expander Separator Low Temperature ESD",          "SIL 2", "Emergency shutdown on low-low temperature - prevent brittle fracture of carbon steel piping",
     "2024-03-10", "2025-03-10", 365, "Healthy",  0.0018, "In Service", "IEC 61511"),
    ("0741-PSV-304",  "0741-V-304", "Demethaniser Column High Pressure ESD",           "SIL 1", "Close feed and product valves on column high-high pressure",
     "2023-11-01", "2024-11-01", 365, "Degraded", 0.0089, "In Service", "IEC 61511"),
    ("0741-ASV-EC301","0741-EC-301","Expander/Recompressor Anti-Surge ESD",            "SIL 2", "Open recycle valve and trip machine on confirmed surge detection",
     "2024-06-01", "2025-06-01", 365, "Healthy",  0.0015, "In Service", "IEC 61511"),
    ("0741-VSV-C302", "0741-C-302", "Recycle Gas Compressor High Vibration Shutdown",  "SIL 1", "Trip compressor on high-high bearing vibration to prevent mechanical failure",
     "2024-04-01", "2025-04-01", 365, "Healthy",  0.0042, "In Service", "IEC 61511"),
]

def seed_sis(cursor):
    cursor.execute("DELETE FROM SIS_Status")
    for r in SIS_DATA:
        tag, etag, desc, sil, func, last_test, next_test, interval_, status, pfd, bypass, standard = r
        cursor.execute("""
            INSERT INTO SIS_Status (
                TagName, EquipmentTag, LoopDescription,
                SIL_Level, SafetyFunction,
                LastProofTestDate, NextProofTestDate, ProofTestIntervalDays,
                Status, PFD, BypassStatus,
                DesignStandard
            ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?)
        """, (tag, etag, desc, sil, func, last_test, next_test, interval_,
              status, pfd, bypass, standard))
    print(f"  Seeded SIS_Status: {len(SIS_DATA)} rows")


# ---------------------------------------------------------------------------
# Material Compatibility
# ---------------------------------------------------------------------------

MATERIALS = [
    ("A516 Gr.70",    "0741-V-302", "Dehydrated Feed Gas (sour)",      10.0,  82.0, 500.0, 2.0,  30.0,
     "NACE MR0175 Compliant", "Low",    None,   "Compatible",  "NACE MR0175 / ISO 15156",
     "Monitor H2S - approaching sour service limit at high upset conditions"),
    ("9% Nickel Steel","0741-V-303", "Cryogenic Hydrocarbon Liquid",  -100.0, 42.0, 420.0, 1.8,  10.0,
     "Cryogenic Grade",              "Low",    -196.0, "Compatible",  "ASME VIII / BS PD 5500",
     "Approved for cryogenic service to -196 degC; impact tested per ASME"),
    ("9% Nickel Steel","0741-V-304", "Cryogenic NGL / Methane",       -120.0, 40.0, 400.0, 1.5,  10.0,
     "Cryogenic Grade",              "Low",    -196.0, "Compatible",  "ASME VIII / BS PD 5500",
     "Full cryogenic design; PWHT required on all welds; brittle fracture review completed"),
    ("Stainless 304L", "0741-E-304", "Propane Refrigerant / Feed Gas",  -30.0, 85.0, 420.0, 1.8, 100.0,
     "NACE MR0175 Compliant", "Low",    -60.0,  "Compatible",  "ASME B31.3",
     "CUI risk at warm end nozzle connections - inspect insulation annually"),
    ("Carbon Steel A333 Gr.6","0741-E-305","Cryogenic Feed Gas / NGL", -120.0, 42.0, 400.0, 1.5, 10.0,
     "Cryogenic Grade",              "Low",    -100.0, "Compatible",  "ASME B31.3 / ASME VIII",
     "Impact tested; approved for low-temperature service"),
    ("Duplex 2205",   "0741-P-303A","NGL Product Liquid (sour)",        40.0,  55.0, 500.0, 1.8, 400.0,
     "NACE MR0175 Compliant", "Low",    -50.0,  "Compatible",  "NACE MR0175",
     "Excellent corrosion resistance in sour NGL service"),
]

def seed_materials(cursor):
    cursor.execute("DELETE FROM Material_Compatibility")
    for r in MATERIALS:
        grade, tag, fluid, maxTemp, maxPress, h2s, co2, chloride, sour, haRisk, bfTemp, compat, standard, notes = r
        cursor.execute("""
            INSERT INTO Material_Compatibility (
                MaterialGrade, EquipmentTag, ProcessFluid,
                MaxTemperature, MaxPressure,
                H2S_Limit, CO2_Limit, ChlorideLimit,
                SourServiceRating, HydrogenAttackRisk, BrittleFractureTemp,
                CompatibilityRating, ApplicableStandard, Notes
            ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)
        """, (grade, tag, fluid, maxTemp, maxPress, h2s, co2, chloride,
              sour, haRisk, bfTemp, compat, standard, notes))
    print(f"  Seeded Material_Compatibility: {len(MATERIALS)} rows")


# ---------------------------------------------------------------------------
# Financial Data
# ---------------------------------------------------------------------------

def seed_financial(cursor):
    cursor.execute("DELETE FROM Financial_Data")
    today = date.today()
    rows = 0
    for d in range(30):
        rec_date = today - timedelta(days=30 - d)
        daily_rate = 420.0 + random.uniform(-20, 20)
        price = 18.5 + random.uniform(-0.5, 0.5)
        revenue = daily_rate * 24 * price
        cursor.execute("""
            INSERT INTO Financial_Data (
                RecordDate, ProductName,
                ProductPrice, PriceUnit,
                DailyProductionRate, DailyRevenue,
                MaintenanceBudgetMonthly, ActualMaintenanceCost,
                DowntimeCostPerHour, Currency
            ) VALUES (?,?,?,?,?,?,?,?,?,?)
        """, (
            rec_date, "NGL Product (C2+)",
            round(price, 2), "USD/bbl",
            round(daily_rate, 1), round(revenue, 2),
            150000.00, round(random.uniform(80000, 140000), 2),
            round(daily_rate * price, 2),
            "USD",
        ))
        rows += 1
    print(f"  Seeded Financial_Data: {rows} rows")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def seed_all():
    print("Connecting to Azure SQL...")
    conn = get_connection()
    cursor = conn.cursor()

    print("\nSeeding tables...")
    seed_equipment(cursor)
    seed_dcs(cursor)
    seed_vibration(cursor)
    seed_maintenance(cursor)
    seed_work_orders(cursor)
    seed_alarms(cursor)
    seed_inspections(cursor)
    seed_spares(cursor)
    seed_production(cursor)
    seed_calibrations(cursor)
    seed_lab_results(cursor)
    seed_sis(cursor)
    seed_materials(cursor)
    seed_financial(cursor)

    conn.commit()
    conn.close()
    print("\nAll seed data committed.")


if __name__ == "__main__":
    seed_all()
