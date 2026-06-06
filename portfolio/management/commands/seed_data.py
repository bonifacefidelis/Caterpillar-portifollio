"""
Management command to seed the database with all portfolio data.
Run with: python manage.py seed_data
"""
from django.core.management.base import BaseCommand
from portfolio.models import DiagnosticCase, RebuildSpec, CommissioningProject


DIAGNOSTIC_CASES = [
    {
        "machine_model": "Cat 345 GC Excavator",
        "issue_title": "Low Hydraulic Power — Main Implement Circuit",
        "category": "exc",
        "situation": "Operator reported sluggish boom and stick response during load cycle. Machine was losing 25–30% rated dig force.",
        "task": "Identify the root cause of power loss without unnecessary parts replacement. Machine was on a live mining site with zero downtime tolerance.",
        "action": "Connected Cat ET and ran active pump calibration routines. Flow data identified a faulty proportional reducing valve on the MCV. Cross-referenced live pressure data with SIS 2.0 factory spec tables before ordering parts.",
        "result": "100% rated flow restored. Repair completed in single 6-hour site visit. Zero warranty return.",
        "result_summary": "Full rated implement force restored — single site visit, no comeback",
        "tools_used": ["Cat ET", "SIS 2.0", "Hydraulic Flow Test", "MCV Calibration"],
        "order": 1,
    },
    {
        "machine_model": "Cat 320 Excavator",
        "issue_title": "Intermittent Swing Motor Cavitation",
        "category": "exc",
        "situation": "Operator reported knocking noise and hesitation during high-inertia swing reversal, most noticeable under full load swing cycles.",
        "task": "Diagnose cavitation source without removing the swing motor. Prevent further internal scoring damage to motor barrel.",
        "action": "Logged swing motor case drain and port pressures via Cat ET during live duty cycle. Identified makeup check valve bypassing under high-inertia reversal. Replaced makeup valve assembly and flushed case drain per contamination control protocol.",
        "result": "Cavitation noise eliminated. Motor operating within spec pressure range on all swing directions.",
        "result_summary": "Cavitation eliminated — component returned to spec without motor removal",
        "tools_used": ["Cat ET", "Pressure Transducers", "Case Drain Analysis", "Contamination Control"],
        "order": 2,
    },
    {
        "machine_model": "Cat 395 Excavator",
        "issue_title": "Main Spool Bypass — Hydraulic Drift Under Load",
        "category": "exc",
        "situation": "Machine failed load-hold test during pre-delivery inspection. Boom drifted 80 mm in 60 seconds under rated load — well outside Cat PDI acceptance spec.",
        "task": "Isolate drift to cylinder seal, load check valve, or main control valve spool before releasing machine to customer.",
        "action": "Isolated cylinder by capping ports — drift continued, confirming the MCV as source. Cat ET live pressure telemetry on boom circuit confirmed spool bypass. Replaced MCV boom section under warranty guidelines. Re-ran PDI drift test.",
        "result": "Drift reduced to 0 mm in 60 seconds. Machine passed full PDI. Warranty claim filed and approved on first submission.",
        "result_summary": "PDI passed — warranty claim approved first submission",
        "tools_used": ["Cat ET", "PDI Checklist", "SIS 2.0", "MCV Isolation"],
        "order": 3,
    },
    {
        "machine_model": "Cat D8T Track-Type Tractor",
        "issue_title": "Electronic Steering Drift — Intermittent Left Pull",
        "category": "doz",
        "situation": "Machine pulling left intermittently under load. Fault was vibration-dependent, only present during hard ripping operations — making it difficult to reproduce for diagnosis.",
        "task": "Find root cause without replacing expensive EPTC module or steering valve assembly on speculation.",
        "action": "Used SIS 2.0 wiring schematics to trace steering position sensor harness routing. Cat ET data logging during ripping captured voltage dropout on left sensor. Found chafed harness at frame contact point. Repaired routing and recalibrated EPTC steering module to factory limits.",
        "result": "Steering drift eliminated on all subsequent test passes. Saved approximately $4,200 in unnecessary valve replacement.",
        "result_summary": "Drift eliminated — $4,200 in unnecessary parts avoided through accurate diagnosis",
        "tools_used": ["Cat ET", "SIS 2.0", "EPTC Calibration", "Harness Tracing"],
        "order": 4,
    },
    {
        "machine_model": "Cat D6T XW",
        "issue_title": "Torque Converter Stall RPM Below Specification",
        "category": "doz",
        "situation": "Operator complained of poor pushing force in hard material. Stall RPM measured 280 RPM below Cat factory spec during TC stall test.",
        "task": "Determine whether stall fault originated in engine, torque converter, or pump modulation system. Machine on a tight contractor schedule.",
        "action": "Cat ET active diagnostic confirmed engine was developing full rated power. Torque converter inlet pressure measured 120 kPa below floor. Traced to worn modulation relief valve in the power train pump. Rebuilt pump on-site using exchange kit. Completed full PDI checklist post-repair.",
        "result": "Stall RPM restored to within ±50 RPM of factory specification. Machine returned to full productivity the same day.",
        "result_summary": "Full rated push force restored — same-day return to production",
        "tools_used": ["Cat ET", "TC Stall Test", "Pump Pressure Test", "PDI Checklist"],
        "order": 5,
    },
    {
        "machine_model": "Cat 140M Motor Grader",
        "issue_title": "Joystick CAN Fault — Blade Implement Unresponsive",
        "category": "grd",
        "situation": "All blade implements became unresponsive mid-shift on a road maintenance project. Cat ET showed multiple simultaneous CAN bus fault codes — suggesting a network-level problem, not a single component failure.",
        "task": "Identify the specific CAN bus node causing network disruption without swapping multiple expensive controllers.",
        "action": "Used Cat ET J1939 bus monitor to identify a broadcast storm originating from the joystick controller node. Isolated the failing node by disconnecting controllers sequentially. Replaced joystick assembly, cleared bus errors, verified all implements through full range of motion.",
        "result": "Full blade articulation restored. Zero fault codes on handover. Machine back to operation within 4 hours.",
        "result_summary": "Full implement control restored — 4-hour total repair time, zero fault codes",
        "tools_used": ["Cat ET", "J1939 CAN Monitor", "SIS 2.0", "Node Isolation"],
        "order": 6,
    },
    {
        "machine_model": "Cat 24 Motor Grader",
        "issue_title": "All-Wheel Drive Engagement Fault — Intermittent Loss",
        "category": "grd",
        "situation": "AWD system dropping out unpredictably on soft ground, reducing traction and causing blade quality issues. Fault code 731-03 logged intermittently.",
        "task": "Confirm whether root cause was sensor, solenoid, or hydraulic circuit before parts replacement. Machine working on a remote civil project.",
        "action": "Cat ET live data showed sensor voltage drifting under operating temperature. SIS 2.0 wiring diagram used to confirm correct supply voltage at ECM connector. Replaced AWD pressure sensor. Monitored live data for 45-minute loaded test cycle.",
        "result": "AWD engagement consistent through entire operating range. No recurrence in subsequent 200 machine hours.",
        "result_summary": "Stable AWD engagement confirmed — no recurrence in 200+ operating hours",
        "tools_used": ["Cat ET", "SIS 2.0", "Live Data Monitoring"],
        "order": 7,
    },
    {
        "machine_model": "Cat C18 Generator Set — 650 kVA",
        "issue_title": "Parallel Synchronisation Failure — Islanded Mode",
        "category": "gen",
        "situation": "Three-generator parallel array at a data centre failing to synchronise. Gen-2 would repeatedly trip the breaker on close attempt, leaving the facility on N+0 redundancy.",
        "task": "Restore N+1 parallel operation without taking all three generators offline simultaneously. Data centre required continuous power throughout the repair.",
        "action": "Cat ET governor data logs showed gen-2 running 2.3 Hz above bus frequency — outside the synchronisation acceptance window. Adjusted Woodward governor droop settings and PID gain parameters to bring frequency stability within 0.2 Hz. Staged re-synchronisation under 80% load.",
        "result": "All three generators parallel synchronised and stable. Facility returned to N+1 redundancy. No power interruption throughout repair.",
        "result_summary": "N+1 redundancy restored — zero data centre power interruption",
        "tools_used": ["Cat ET", "Woodward Governor", "Droop/PID Tuning", "Load Bank Test"],
        "order": 8,
    },
    {
        "machine_model": "Cat C32 Generator Set — 1000 kVA",
        "issue_title": "Governor Instability — Hunting Under Variable Load",
        "category": "gen",
        "situation": "Generator supplied to a remote mine camp exhibiting ±8% speed hunting when large HVAC compressors cycled on and off. Voltage fluctuation was causing UPS alarms and computer equipment resets.",
        "task": "Stabilise governor response to large step loads without compromising steady-state frequency accuracy. Camp had no backup power.",
        "action": "Cat ET logged governor actuator response curves during HVAC step-load events. Identified gain settings optimised for steady loads, not transient response. Increased integral gain and reduced derivative gain incrementally. Ran 20-cycle step load test to confirm stability.",
        "result": "Speed hunting reduced from ±8% to ±0.8% under full step-load cycles. UPS alarms eliminated.",
        "result_summary": "Speed hunting cut from ±8% to ±0.8% — UPS alarms eliminated",
        "tools_used": ["Cat ET", "Governor Tuning", "Step Load Testing", "VisionLink"],
        "order": 9,
    },
]

REBUILD_SPECS = [
    {
        "category": "engines",
        "title": "C15 ACERT — In-Frame Overhaul",
        "subtitle": "D9T / 390F Application · Bare Block Buildup",
        "specs": [
            {"key": "Liner Protrusion", "value": "+0.030 – +0.075 mm"},
            {"key": "Crankshaft Main Journal Diameter", "value": "114.993 – 115.008 mm"},
            {"key": "Crankshaft Pin Journal Diameter", "value": "82.976 – 82.991 mm"},
            {"key": "Crankshaft Journal Taper / Out-of-Round", "value": "≤ 0.013 mm"},
            {"key": "Connecting Rod Side Clearance", "value": "0.15 – 0.51 mm"},
            {"key": "Head Bolt Torque (Final)", "value": "270 N·m + 90°"},
            {"key": "Main Bearing Bolt (Final)", "value": "180 N·m + 90°"},
            {"key": "Valve Lash — Intake", "value": "0.38 mm (cold)"},
            {"key": "Valve Lash — Exhaust", "value": "0.64 mm (cold)"},
        ],
        "note": "Method: Liner protrusion verified at 4 points with Mitutoyo dial gauge before head installation. Crankshaft journals measured at 8 positions per pin. All readings recorded on Cat rebuild sheet filed with dealer warranty documentation.",
        "order": 1,
    },
    {
        "category": "engines",
        "title": "C9 ACERT — Out-of-Frame Overhaul",
        "subtitle": "336D Application · Complete Strip & Rebuild",
        "specs": [
            {"key": "Liner Protrusion", "value": "+0.025 – +0.076 mm"},
            {"key": "Piston-to-Head Clearance", "value": "0.50 – 0.80 mm"},
            {"key": "Valve Bridge Clearance", "value": "0.15 mm nominal"},
            {"key": "Oil Pump Gear Tip Clearance", "value": "0.025 – 0.152 mm"},
            {"key": "Camshaft Journal Clearance", "value": "0.038 – 0.127 mm"},
            {"key": "Head Bolt Torque (Final)", "value": "215 N·m + 90°"},
            {"key": "Rod Bolt Torque (Final)", "value": "70 N·m + 60°"},
            {"key": "EUI Injector Hold-Down", "value": "55 N·m"},
            {"key": "Post-Build EUI Trim", "value": "Cat ET calibration"},
        ],
        "note": "Post-build: ACERT aftertreatment recalibrated via Cat ET after reassembly. Full SIS 2.0 rebuild procedure followed. Break-in cycle: 30 min no-load, 30 min half-load, 2 hr full load.",
        "order": 2,
    },
    {
        "category": "trans",
        "title": "D8T Power Shift Transmission",
        "subtitle": "Full Planetary Pack Overhaul · Cat Dealer Standard",
        "specs": [
            {"key": "Clutch Pack Clearance", "value": "1.50 – 2.00 mm"},
            {"key": "Planet Gear End Float", "value": "0.10 – 0.38 mm"},
            {"key": "Ring Gear Backlash", "value": "0.13 – 0.38 mm"},
            {"key": "Bearing Pre-load", "value": "Per SIS torque table"},
            {"key": "Final Drive Flange Bolt", "value": "Torque-turn spec"},
            {"key": "Oil Pressure — Lube Circuit", "value": "280 – 420 kPa"},
            {"key": "Oil Pressure — Modulation", "value": "Cat ET calibration"},
            {"key": "Stall Speed (post-rebuild)", "value": "1680 ± 50 RPM"},
        ],
        "note": "Method: Clutch pack clearances measured with feeler gauges at 3 positions per pack (0°, 120°, 240°). Shim selection calculated and recorded. Post-build modulation pressure calibrated via Cat ET active diagnostic.",
        "order": 3,
    },
    {
        "category": "trans",
        "title": "Cat 936H Wheel Loader Transmission",
        "subtitle": "Countershaft Assembly · Full Strip & Rebuild",
        "specs": [
            {"key": "Input Shaft End Float", "value": "0.13 – 0.51 mm"},
            {"key": "Output Shaft End Float", "value": "0.10 – 0.38 mm"},
            {"key": "Gear Mesh Backlash", "value": "0.13 – 0.38 mm"},
            {"key": "Lube Relief Setting", "value": "280 kPa nominal"},
            {"key": "Modulation Pressure", "value": "Cat ET calibrated"},
            {"key": "Output Flange Nut", "value": "1100 N·m"},
            {"key": "Break-in Cycle", "value": "No-load / half / full"},
        ],
        "note": "Pressure calibration via Cat ET with all solenoid trims within ±5% of nominal. Zero leaks confirmed on 2-hour loaded break-in.",
        "order": 4,
    },
    {
        "category": "pumps",
        "title": "Main Implement Pump — Cat 345GC",
        "subtitle": "Variable Displacement Axial Piston · Excavator",
        "specs": [
            {"key": "Barrel-to-Valve Plate Running Gap", "value": "0.015 – 0.030 mm"},
            {"key": "Slipper Retainer Flatness", "value": "≤ 0.015 mm"},
            {"key": "Piston-to-Bore Clearance", "value": "0.025 – 0.051 mm"},
            {"key": "Shaft Seal", "value": "New seal — flush housing"},
            {"key": "Maximum Output Pressure", "value": "380 bar (full stop)"},
            {"key": "Cleanliness Standard", "value": "ISO 16/14/11"},
            {"key": "Case Drain Leakage (max)", "value": "Per SIS spec at full pressure"},
        ],
        "note": "CC protocol: All internals cleaned in Cat-certified solvent and dried with clean filtered air. New parts stored in sealed bags until moment of installation. Flush performed after installation before final pressure test.",
        "order": 5,
    },
    {
        "category": "pumps",
        "title": "Fan Drive & Brake Pump — Cat D11T",
        "subtitle": "Fixed Displacement Gear Pump · Mining Dozer",
        "specs": [
            {"key": "Gear Tip-to-Body Clearance", "value": "0.038 – 0.076 mm"},
            {"key": "Gear End Clearance", "value": "0.025 – 0.076 mm"},
            {"key": "Port Plate Flatness", "value": "≤ 0.008 mm"},
            {"key": "Pressure Relief Valve Setting", "value": "Per SIS spec"},
            {"key": "Fan Speed (post-install check)", "value": "Verified via Cat ET"},
            {"key": "Brake Accumulator Hold", "value": "5 min @ rated pressure"},
        ],
        "note": "Port plate lapped on calibrated surface plate and measured with dial indicator at 6 positions. Fan speed verified via Cat ET VisionLink live data at rated engine RPM.",
        "order": 6,
    },
]

COMMISSIONING_PROJECTS = [
    {
        "label": "Featured Project · Mining",
        "title": "Cat D11T Mining Dozer — Field Assembly",
        "subtitle": "Multi-truck freight delivery · Remote mining site · 14-day mobilisation window",
        "stats": [
            {"num": "14", "label": "Day window"},
            {"num": "72T", "label": "Main frame"},
            {"num": "6", "label": "Trucks"},
            {"num": "4", "label": "Man crew"},
        ],
        "phases": [
            {
                "num": 1,
                "title": "Site Preparation & Lifting Safety Plan",
                "body": "Prepared crane load charts, rigging diagrams, and lifting point certification for all major assemblies prior to machine arrival. Coordinated laydown area layout, mat placement for soft ground, and crane positioning for each lift sequence. Conducted toolbox talks with full ground crew before each major lift operation.",
                "tags": ["Crane load charts", "Rigging diagrams", "Lifting point certification", "Toolbox talks"],
            },
            {
                "num": 2,
                "title": "Main Frame & Structural Assembly",
                "body": "Main frame placed on assembly stands at correct height for powertrain drop. On-site line boring of final drive housings completed to Cat dealer tolerances before final drive installation. All structural fasteners torqued to spec and angle-marked. ROPS certification documented and filed.",
                "tags": ["Line boring", "Torque-angle fastening", "ROPS certification", "Hydraulic line capping"],
            },
            {
                "num": 3,
                "title": "Powertrain Drop & Engine Installation",
                "body": "C27 engine and power train lowered as assembly onto frame using 50-tonne crane with custom spreader bar. Engine mounts torqued to spec in cross-sequence pattern. All drive couplings aligned and measured before final bolt-up. Transmission shift linkage verified against SIS 2.0 installation diagrams.",
                "tags": ["Spreader bar rigging", "Drive coupling alignment", "SIS 2.0 procedure", "Contamination control"],
            },
            {
                "num": 4,
                "title": "Undercarriage & Track Installation",
                "body": "Equaliser bar, roller frames, and track rollers installed to specification. 22-shoe track groups assembled on ground and installed using hydraulic track press. Initial track tension set using Cat measured-sag method. Track tension rechecked after first 8-hour run-in cycle.",
                "tags": ["Hydraulic track press", "Measured-sag tensioning", "Sprocket wear baseline", "8-hour run-in recheck"],
            },
            {
                "num": 5,
                "title": "Cab, Blade & Final Systems",
                "body": "ROPS/FOPS cab installed and fastened to torque spec. Blade C-frame and cutting edge assembled on ground before final lift and pin installation. All hydraulic connections made and system flushed. Electrical harness routing verified against SIS 2.0 wiring diagrams.",
                "tags": ["ROPS/FOPS installation", "Blade C-frame assembly", "Hydraulic flush", "Harness routing check"],
            },
            {
                "num": 6,
                "title": "PDI, Software Flashing & VisionLink Commissioning",
                "body": "Full Cat PDI checklist completed: all fluid levels, pressures, temperatures, and electrical systems verified before first loaded operation. Cat ET used to clear factory transport codes, perform initial ECM calibrations, and flash all controllers to current software versions. Product Link / VisionLink telematics enrolled and confirmed transmitting to customer fleet portal.",
                "tags": ["Cat PDI checklist", "Cat ET calibrations", "ECM software flash", "Product Link enrolment", "VisionLink activation"],
            },
        ],
        "order": 1,
    },
    {
        "label": "Project · Civil Construction",
        "title": "Cat 395 Excavator — Field Assembly",
        "subtitle": "Split-freight delivery · Confined urban site · 5-day assembly",
        "stats": [
            {"num": "5", "label": "Day window"},
            {"num": "90T", "label": "Operating weight"},
            {"num": "3", "label": "Trucks"},
            {"num": "0", "label": "Defects at PDI"},
        ],
        "phases": [
            {
                "num": 1,
                "title": "Lower Frame, Undercarriage & Track Assembly",
                "body": "Lower frame placed and levelled on timber mats. Roller frame and equaliser bar assembly lifted into position. Track shoes assembled on ground and installed using hydraulic press. Initial track tension set to Cat specification — confirmed at 50 mm sag on both sides.",
                "tags": ["Levelling & mat placement", "Track assembly", "Tension verification"],
            },
            {
                "num": 2,
                "title": "Upper Frame, Slew Ring & Swing Drive",
                "body": "Upper frame lowered onto slew ring bearing. All slew ring bolts torqued in star pattern to spec. Swing drive pinion meshed and backlash measured at 4 positions. Swing drive oil filled and parking brake function verified.",
                "tags": ["Slew ring torque", "Backlash measurement", "Swing brake test"],
            },
            {
                "num": 3,
                "title": "Boom, Stick & Bucket Assembly",
                "body": "Boom pinned to upper frame with all pins greased and locked. Boom cylinders connected and hydraulic lines made up per SIS 2.0 routing diagrams. Stick pinned to boom and bucket attached. Hydraulic system flushed before function test.",
                "tags": ["Pin installation", "Hydraulic routing", "System flush"],
            },
            {
                "num": 4,
                "title": "PDI & VisionLink Commissioning",
                "body": "Full PDI checklist completed. Cat ET used for initial calibrations, pump flow setup, and implement pressure verification. All systems checked through full range of motion. Zero active fault codes at handover. VisionLink enrolled and confirmed reporting to customer portal.",
                "tags": ["Cat PDI checklist", "Pump calibration", "Cat ET", "VisionLink activation"],
            },
        ],
        "order": 2,
    },
]


class Command(BaseCommand):
    help = 'Seed the database with portfolio data'

    def handle(self, *args, **options):
        self.stdout.write('Seeding diagnostic cases...')
        DiagnosticCase.objects.all().delete()
        for data in DIAGNOSTIC_CASES:
            DiagnosticCase.objects.create(**data)
        self.stdout.write(self.style.SUCCESS(f'  ✓ {len(DIAGNOSTIC_CASES)} diagnostic cases created'))

        self.stdout.write('Seeding rebuild specs...')
        RebuildSpec.objects.all().delete()
        for data in REBUILD_SPECS:
            RebuildSpec.objects.create(**data)
        self.stdout.write(self.style.SUCCESS(f'  ✓ {len(REBUILD_SPECS)} rebuild specs created'))

        self.stdout.write('Seeding commissioning projects...')
        CommissioningProject.objects.all().delete()
        for data in COMMISSIONING_PROJECTS:
            CommissioningProject.objects.create(**data)
        self.stdout.write(self.style.SUCCESS(f'  ✓ {len(COMMISSIONING_PROJECTS)} projects created'))

        self.stdout.write(self.style.SUCCESS('\n✓ Database seeded successfully!'))
