"""
Database Schema Definitions for Oil & Gas MAGS
At this stage the schema should cover most of what mags can do
Excluded the Equipment manuals and global standards 
"""

# Equipment Master Table
CREATE_EQUIPMENT_MASTER = """
CREATE TABLE Equipment_Master (
    EquipmentID INT PRIMARY KEY IDENTITY(1,1),
    EquipmentTag NVARCHAR(50) UNIQUE NOT NULL,
    EquipmentType NVARCHAR(50) NOT NULL,
    Description NVARCHAR(200),
    Manufacturer NVARCHAR(100),
    Model NVARCHAR(100),
    SerialNumber NVARCHAR(100),
    InstallDate DATE,
    Criticality NVARCHAR(20),
    
    -- Design Parameters
    DesignPressure FLOAT,
    DesignPressureUnit NVARCHAR(10),
    DesignTemperature FLOAT,
    DesignTemperatureUnit NVARCHAR(10),
    
    -- Rotating Equipment Specific
    DesignFlow FLOAT,
    FlowUnit NVARCHAR(20),
    DesignHead FLOAT,
    NPSHRequired FLOAT,
    MinContinuousFlow FLOAT,
    RatedSpeed FLOAT,
    RatedPower FLOAT,
    
    -- Fixed Equipment Specific
    DesignThickness FLOAT,
    CorrosionAllowance FLOAT,
    Material NVARCHAR(100),
    
    -- Location
    UnitArea NVARCHAR(50),
    ProcessUnit NVARCHAR(50),
    
    -- Documentation
    DatasheetPath NVARCHAR(500),
    PIDReference NVARCHAR(100),
    
    -- Status
    OperationalStatus NVARCHAR(20),
    LastInspectionDate DATE,
    NextInspectionDate DATE
);
"""

# DCS Historian Table
CREATE_DCS_HISTORIAN = """
CREATE TABLE DCS_Historian (
    RecordID INT PRIMARY KEY IDENTITY(1,1),
    TagName NVARCHAR(50) NOT NULL,
    EquipmentTag NVARCHAR(50),
    TagType NVARCHAR(50),
    Description NVARCHAR(200),
    CurrentValue FLOAT,
    Unit NVARCHAR(20),
    Timestamp DATETIME NOT NULL,
    
    -- Operating Limits
    LowLowLimit FLOAT,
    LowLimit FLOAT,
    HighLimit FLOAT,
    HighHighLimit FLOAT,
    
    -- Design/Normal Operating Point
    DesignValue FLOAT,
    NormalOperatingMin FLOAT,
    NormalOperatingMax FLOAT,
    
    -- Alarm Status
    AlarmStatus NVARCHAR(20),
    
    -- Quality
    Quality NVARCHAR(20)
);

CREATE INDEX IX_DCS_Equipment ON DCS_Historian(EquipmentTag);
CREATE INDEX IX_DCS_TagType ON DCS_Historian(TagType);
CREATE INDEX IX_DCS_Timestamp ON DCS_Historian(Timestamp);
"""

# Vibration Data Table
CREATE_VIBRATION_DATA = """
CREATE TABLE Vibration_Data (
    VibrationID INT PRIMARY KEY IDENTITY(1,1),
    EquipmentTag NVARCHAR(50) NOT NULL,
    MeasurementDate DATETIME NOT NULL,
    
    -- Vibration Readings
    VibrationOverall FLOAT,
    VibrationUnit NVARCHAR(10),
    MeasurementLocation NVARCHAR(50),
    
    -- ISO 10816 Classification
    ISO10816Zone NVARCHAR(5),
    
    -- FFT Analysis (simplified)
    Peak1X FLOAT,
    Peak2X FLOAT,
    Peak3X FLOAT,
    BPFO_Amplitude FLOAT,
    BPFI_Amplitude FLOAT,
    
    -- Trend
    Trend NVARCHAR(20),
    
    -- Bearing Temperatures
    BearingTempDE FLOAT,
    BearingTempNDE FLOAT,
    
    -- Notes
    AnalystNotes NVARCHAR(500)
);

CREATE INDEX IX_Vibration_Equipment ON Vibration_Data(EquipmentTag);
CREATE INDEX IX_Vibration_Date ON Vibration_Data(MeasurementDate);
"""

# Maintenance Records Table
CREATE_MAINTENANCE_RECORDS = """
CREATE TABLE Maintenance_Records (
    RecordID INT PRIMARY KEY IDENTITY(1,1),
    EquipmentTag NVARCHAR(50) NOT NULL,
    WorkOrderNumber NVARCHAR(50) UNIQUE,
    MaintenanceType NVARCHAR(50),
    
    -- Work Details
    WorkDescription NVARCHAR(500),
    FailureMode NVARCHAR(200),
    RootCause NVARCHAR(500),
    CorrectiveAction NVARCHAR(500),
    
    -- Timing
    StartDate DATETIME,
    CompletionDate DATETIME,
    DowntimeHours FLOAT,
    
    -- Resources
    LaborHours FLOAT,
    Cost DECIMAL(10,2),
    SparesUsed NVARCHAR(500),
    Contractor NVARCHAR(100),
    
    -- Impact
    ProductionLoss DECIMAL(10,2),
    SafetyIncident NVARCHAR(10),
    
    -- Documentation
    TechnicianNotes NVARCHAR(1000),
    PhotosPath NVARCHAR(500)
);

CREATE INDEX IX_Maintenance_Equipment ON Maintenance_Records(EquipmentTag);
CREATE INDEX IX_Maintenance_Date ON Maintenance_Records(StartDate);
"""

# Work Orders Table
CREATE_WORK_ORDERS = """
CREATE TABLE Work_Orders (
    WorkOrderID INT PRIMARY KEY IDENTITY(1,1),
    WorkOrderNumber NVARCHAR(50) UNIQUE NOT NULL,
    EquipmentTag NVARCHAR(50) NOT NULL,
    
    -- Status
    Status NVARCHAR(20),
    Priority NVARCHAR(20),
    
    -- Timing
    CreatedDate DATETIME,
    PlannedStartDate DATETIME,
    PlannedEndDate DATETIME,
    EstimatedDuration FLOAT,
    
    -- Requirements
    WorkScope NVARCHAR(1000),
    RequiredSpares NVARCHAR(500),
    RequiredResources NVARCHAR(500),
    RequiredPermits NVARCHAR(200),
    
    -- Impact
    ProductionImpact NVARCHAR(200),
    SafetyRisk NVARCHAR(200),
    
    -- Planning
    BreakInWindow NVARCHAR(200),
    AlternativeEquipment NVARCHAR(100),
    
    -- Approvals
    RequestedBy NVARCHAR(100),
    ApprovedBy NVARCHAR(100),
    ApprovalDate DATETIME
);

CREATE INDEX IX_WorkOrder_Equipment ON Work_Orders(EquipmentTag);
CREATE INDEX IX_WorkOrder_Status ON Work_Orders(Status);
"""

# Alarms Log Table
CREATE_ALARMS_LOG = """
CREATE TABLE Alarms_Log (
    AlarmID INT PRIMARY KEY IDENTITY(1,1),
    TagName NVARCHAR(50) NOT NULL,
    EquipmentTag NVARCHAR(50),
    AlarmType NVARCHAR(50),
    AlarmDescription NVARCHAR(200),
    
    -- Timing
    AlarmTime DATETIME NOT NULL,
    AcknowledgeTime DATETIME,
    ClearTime DATETIME,
    AlarmDuration INT,
    
    -- Values
    AlarmValue FLOAT,
    AlarmLimit FLOAT,
    Unit NVARCHAR(20),
    
    -- Priority
    Priority NVARCHAR(20),
    
    -- Response
    AcknowledgedBy NVARCHAR(100),
    OperatorNotes NVARCHAR(500),
    
    -- Alarm Quality Flags
    Chattering BIT,
    Stale BIT,
    FirstOut BIT
);

CREATE INDEX IX_Alarm_Equipment ON Alarms_Log(EquipmentTag);
CREATE INDEX IX_Alarm_Time ON Alarms_Log(AlarmTime);
"""

# Inspection Records Table
CREATE_INSPECTION_RECORDS = """
CREATE TABLE Inspection_Records (
    InspectionID INT PRIMARY KEY IDENTITY(1,1),
    EquipmentTag NVARCHAR(50) NOT NULL,
    InspectionDate DATE NOT NULL,
    InspectionType NVARCHAR(50),
    
    -- Thickness Data
    MeasurementPoint NVARCHAR(50),
    NominalThickness FLOAT,
    MeasuredThickness FLOAT,
    MinimumThickness FLOAT,
    CorrosionRate FLOAT,
    RemainingLife FLOAT,
    
    -- Inspection Findings
    DefectType NVARCHAR(100),
    Severity NVARCHAR(20),
    
    -- RBI Data
    ConsequenceCategory NVARCHAR(20),
    LikelihoodCategory NVARCHAR(20),
    RiskLevel NVARCHAR(20),
    
    -- Actions
    RecommendedAction NVARCHAR(500),
    NextInspectionDate DATE,
    
    -- Inspector
    Inspector NVARCHAR(100),
    InspectionReport NVARCHAR(500)
);

CREATE INDEX IX_Inspection_Equipment ON Inspection_Records(EquipmentTag);
CREATE INDEX IX_Inspection_Date ON Inspection_Records(InspectionDate);
"""

# Spare Parts Inventory Table
CREATE_SPARE_PARTS = """
CREATE TABLE Spare_Parts_Inventory (
    PartID INT PRIMARY KEY IDENTITY(1,1),
    PartNumber NVARCHAR(50) UNIQUE NOT NULL,
    PartDescription NVARCHAR(200),
    EquipmentType NVARCHAR(50),
    ApplicableEquipment NVARCHAR(500),
    
    -- Inventory
    QuantityOnHand INT,
    MinimumStock INT,
    ReorderPoint INT,
    LeadTimeDays INT,
    
    -- Cost
    UnitCost DECIMAL(10,2),
    Currency NVARCHAR(10),
    
    -- Supplier
    Supplier NVARCHAR(100),
    LastOrderDate DATE,
    
    -- Criticality
    Criticality NVARCHAR(20),
    
    -- Location
    WarehouseLocation NVARCHAR(100),
    
    -- Part Type
    PartCategory NVARCHAR(50)
);

CREATE INDEX IX_SpareParts_Type ON Spare_Parts_Inventory(EquipmentType);
"""

# Production Schedule Table
CREATE_PRODUCTION_SCHEDULE = """
CREATE TABLE Production_Schedule (
    ScheduleID INT PRIMARY KEY IDENTITY(1,1),
    Date DATE NOT NULL,
    Shift NVARCHAR(20),
    
    -- Production Targets
    ProductName NVARCHAR(100),
    TargetProduction FLOAT,
    ActualProduction FLOAT,
    Unit NVARCHAR(20),
    
    -- Feedstock
    FeedRate FLOAT,
    FeedType NVARCHAR(100),
    
    -- Utilities Consumption
    SteamConsumption FLOAT,
    PowerConsumption FLOAT,
    CoolingWaterFlow FLOAT,
    FuelGasConsumption FLOAT,
    
    -- Unit Status
    UnitArea NVARCHAR(50),
    OperatingRate FLOAT,
    
    -- Events
    PlannedShutdown BIT,
    UnplannedShutdown BIT,
    ShutdownReason NVARCHAR(200)
);

CREATE INDEX IX_Production_Date ON Production_Schedule(Date);
CREATE INDEX IX_Production_Unit ON Production_Schedule(UnitArea);
"""

# Calibration Records Table
CREATE_CALIBRATION_RECORDS = """
CREATE TABLE Calibration_Records (
    CalibrationID INT PRIMARY KEY IDENTITY(1,1),
    TagName NVARCHAR(50) NOT NULL,
    InstrumentType NVARCHAR(50),
    
    -- Calibration Details
    CalibrationDate DATE NOT NULL,
    NextCalibrationDate DATE,
    CalibrationInterval INT,
    
    -- Test Results
    AsFoundLower FLOAT,
    AsFoundUpper FLOAT,
    AsLeftLower FLOAT,
    AsLeftUpper FLOAT,
    Unit NVARCHAR(20),
    
    -- Pass/Fail
    CalibrationStatus NVARCHAR(20),
    DeviationPercent FLOAT,
    
    -- Standards Used
    CalibrationStandard NVARCHAR(100),
    StandardCertNumber NVARCHAR(100),
    
    -- Technician
    Technician NVARCHAR(100),
    Contractor NVARCHAR(100),
    
    -- Documentation
    CertificatePath NVARCHAR(500)
);

CREATE INDEX IX_Calibration_Tag ON Calibration_Records(TagName);
CREATE INDEX IX_Calibration_Date ON Calibration_Records(CalibrationDate);
"""

# Lab Results Table  (Process Engineer - retrieve_lab_results)
CREATE_LAB_RESULTS = """
CREATE TABLE Lab_Results (
    SampleID INT PRIMARY KEY IDENTITY(1,1),
    EquipmentTag NVARCHAR(50),
    SamplePoint NVARCHAR(100) NOT NULL,
    SampleDate DATETIME NOT NULL,

    -- Sample Identity
    SampleType NVARCHAR(50),
    StreamName NVARCHAR(100),

    -- Key Parameters
    Parameter NVARCHAR(100) NOT NULL,
    Value FLOAT NOT NULL,
    Unit NVARCHAR(30),

    -- Spec Limits
    SpecMin FLOAT,
    SpecMax FLOAT,
    Result NVARCHAR(20),

    -- Analysis
    AnalysisMethod NVARCHAR(100),
    Laboratory NVARCHAR(100),
    Analyst NVARCHAR(100)
);

CREATE INDEX IX_Lab_Equipment ON Lab_Results(EquipmentTag);
CREATE INDEX IX_Lab_Date ON Lab_Results(SampleDate);
CREATE INDEX IX_Lab_Parameter ON Lab_Results(Parameter);
"""

# SIS Status Table  (E&I Engineer - evaluate_sis_status)
CREATE_SIS_STATUS = """
CREATE TABLE SIS_Status (
    SISID INT PRIMARY KEY IDENTITY(1,1),
    TagName NVARCHAR(50) NOT NULL,
    EquipmentTag NVARCHAR(50),
    LoopDescription NVARCHAR(200),

    -- SIL Classification
    SIL_Level NVARCHAR(10),
    SafetyFunction NVARCHAR(200),

    -- Proof Test
    LastProofTestDate DATE,
    NextProofTestDate DATE,
    ProofTestIntervalDays INT,

    -- Health
    Status NVARCHAR(30),
    PFD FLOAT,
    BypassStatus NVARCHAR(20),
    BypassReason NVARCHAR(200),
    BypassStartDate DATETIME,

    -- Last Demand
    LastDemandDate DATETIME,
    LastDemandResult NVARCHAR(50),

    -- Standard
    DesignStandard NVARCHAR(50)
);

CREATE INDEX IX_SIS_Tag ON SIS_Status(TagName);
CREATE INDEX IX_SIS_Equipment ON SIS_Status(EquipmentTag);
"""

# Material Compatibility Table  (FEI - check_material_compatibility)
CREATE_MATERIAL_COMPATIBILITY = """
CREATE TABLE Material_Compatibility (
    CompatID INT PRIMARY KEY IDENTITY(1,1),
    MaterialGrade NVARCHAR(100) NOT NULL,
    EquipmentTag NVARCHAR(50),

    -- Process Conditions
    ProcessFluid NVARCHAR(100),
    MaxTemperature FLOAT,
    MaxPressure FLOAT,

    -- Corrosive Species
    H2S_Limit FLOAT,
    CO2_Limit FLOAT,
    ChlorideLimit FLOAT,

    -- Risk Flags
    SourServiceRating NVARCHAR(30),
    HydrogenAttackRisk NVARCHAR(20),
    BrittleFractureTemp FLOAT,
    CompatibilityRating NVARCHAR(30),

    -- Standard / Notes
    ApplicableStandard NVARCHAR(100),
    Notes NVARCHAR(500)
);

CREATE INDEX IX_MatCompat_Equipment ON Material_Compatibility(EquipmentTag);
CREATE INDEX IX_MatCompat_Material ON Material_Compatibility(MaterialGrade);
"""

# Financial Data Table  (Reliability Engineer - NPV, cost-of-delay)
CREATE_FINANCIAL_DATA = """
CREATE TABLE Financial_Data (
    FinancialID INT PRIMARY KEY IDENTITY(1,1),
    RecordDate DATE NOT NULL,

    -- Product Pricing
    ProductName NVARCHAR(100),
    ProductPrice DECIMAL(10,2),
    PriceUnit NVARCHAR(30),

    -- Production Revenue
    DailyProductionRate FLOAT,
    DailyRevenue DECIMAL(12,2),

    -- Maintenance Costs
    MaintenanceBudgetMonthly DECIMAL(12,2),
    ActualMaintenanceCost DECIMAL(12,2),

    -- Downtime Cost
    DowntimeCostPerHour DECIMAL(10,2),

    -- Currency
    Currency NVARCHAR(10)
);

CREATE INDEX IX_Financial_Date ON Financial_Data(RecordDate);
"""

# List of all CREATE statements
ALL_TABLES = [
    ("Equipment_Master", CREATE_EQUIPMENT_MASTER),
    ("DCS_Historian", CREATE_DCS_HISTORIAN),
    ("Vibration_Data", CREATE_VIBRATION_DATA),
    ("Maintenance_Records", CREATE_MAINTENANCE_RECORDS),
    ("Work_Orders", CREATE_WORK_ORDERS),
    ("Alarms_Log", CREATE_ALARMS_LOG),
    ("Inspection_Records", CREATE_INSPECTION_RECORDS),
    ("Spare_Parts_Inventory", CREATE_SPARE_PARTS),
    ("Production_Schedule", CREATE_PRODUCTION_SCHEDULE),
    ("Calibration_Records", CREATE_CALIBRATION_RECORDS),
    ("Lab_Results", CREATE_LAB_RESULTS),
    ("SIS_Status", CREATE_SIS_STATUS),
    ("Material_Compatibility", CREATE_MATERIAL_COMPATIBILITY),
    ("Financial_Data", CREATE_FINANCIAL_DATA),
]