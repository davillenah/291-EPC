# Fire Detection Engineering Procedure

**Status:** DRAFT for the owner's review and approval (2026-11-30). Nothing in this document has been approved.

**Scope:** fire detection and alarm only: detection, manual initiation, notification, the control and indicating equipment, power, networking and the interfaces with other building systems. **Suppression and firefighting systems are out of scope** and will be a separate workstream; where detection triggers them, only the interface is described.

**What this is:** how an engineering company really designs, delivers, commissions and hands over a fire detection and alarm system, from the client's brief to the maintenance regime. The Harness appears only in section 10, where it is compared with this procedure; the Harness must adapt to the process, not the other way round.

**What this is not:** a design code. It does not state code values except where the research found them (section 6, all marked Research-Derived, Pending Verification). Wherever a value comes from a code or the authority, the procedure says so and who supplies it.

## 0. How to read this document

| Label | Meaning |
|---|---|
| **[EP]** | Established engineering practice, written from general engineering knowledge. It is the author's description; the owner reviews it. No code text was read for it. |
| **[RD]** | **Research-Derived, Pending Verification.** It comes from the research passes of 2026-11-30 (`docs/governance/RESEARCH_FIRE_DETECTION.md`). The basis is explained next to it. Not authoritative. |
| **[OD]** | An owner decision, a standard, a datum of the project or an authority requirement that a person must supply. |

Standards named here are **leads to verify**, not requirements that were read. Two research agents tried to read them and could not (NFPA 72, BS 5839-1, EN 54-14 and the EN 54 parts are paywalled); the numbers found come from secondary pages. The Argentine context is assumed (Ley 19587 and Decreto 351/79 Annex VII, provincial and municipal fire codes, the fire brigade's requirements, NFPA 72 and EN 54 commonly cited in tenders) **[OD: which set applies to each project]**.

Abbreviations: FACP fire alarm control panel (control and indicating equipment, CIE); MCP manual call point; NAC notification appliance circuit; SLC signalling line circuit (loop); ASD aspirating smoke detector; ARC alarm receiving centre; AHJ authority having jurisdiction; BMS building management system; C&E cause and effect; EoR engineer of record; ATEX explosive atmospheres; HVAC heating, ventilation and air conditioning; FAT/SAT factory/site acceptance tests; O&M operation and maintenance.

## 1. Principles

1. **The fire strategy comes first.** Detection exists to serve a fire safety objective (life safety, property protection, business continuity, heritage) defined in the fire strategy and the risk assessment. The system is designed from that objective, not from a count of detectors.
2. **The authority and the insurer set minimums.** The AHJ, the fire brigade and the insurer may require more than the standard; their requirements are recorded as inputs with their source.
3. **One engineer of record signs**, and the design person is named on the documents. Every calculation, drawing and report is a draft until reviewed.
4. **Phases with gates**, as in the PV procedure: each ends with reviewed outputs.
5. **Fail-safe thinking.** Supervision of circuits, power, communications and the signalling to the authority is part of the design, not an option; a fault must be reported.
6. **False alarms are a design input**: detector choice, siting, environment and the cause-and-effect logic decide the false-alarm rate; unwanted evacuations and shutdowns have a cost.
7. **Interfaces are managed** with HVAC, lifts, doors, security, BMS, smoke control, suppression and voice evacuation; each interface has an owner, a signal list and a test.
8. **Documents are controlled** (revisions, transmittals) and the system's records are kept for its whole life: as-builts, test records, the logbook.

## 2. Disciplines and roles

| Discipline | Role in a fire detection project |
|---|---|
| Fire engineering | Fire strategy, risk assessment, fire zones and compartments, performance objectives, evacuation strategy, approval by the authority. |
| Electrical / fire alarm design | Detection concept and design, panels and loops, power, cabling, calculations, specifications, documentation. |
| Architecture | Building layout, compartments, ceilings, finishes, signage, escape routes, integration of devices. |
| HVAC and smoke control | Air-handling shutdown, smoke dampers, smoke extraction and pressurisation: signals and tests. |
| Mechanical / process | Hazards, hazardous areas, equipment that needs detection or shutdown. |
| Security, IT and BMS | Access-control release, CCTV, network, remote monitoring, cybersecurity, integration. |
| Structures | Little: supports and penetrations; fire stopping with the architect. |
| HSE | Hazard review, permits, hot-work and isolation during works, the maintenance regime. |
| Procurement | Equipment and installation tenders, bid comparison, approved-equipment lists. |
| Installer / contractor | Installation, labelling, testing, as-built. |
| Commissioning | Test plan, tests, witness by the authority, acceptance. |
| Maintainer / operator | Periodic testing, servicing, false-alarm management, logbook. |
| Authority having jurisdiction | Approval of the strategy and the design, witness of acceptance, certification. |
| Client / owner | Requirements, access, approvals, responsible person for the system. |

## 3. Phase model

| Phase | Name | Purpose | Gate |
|---|---|---|---|
| F0 | Brief | Understand the building, the client's objectives and the constraints. | Brief accepted; go/no-go. |
| F1 | Fire strategy and risk basis | Obtain or develop the fire strategy and the risk assessment; set the detection objectives, the standards and the authority's requirements. | Design basis of the fire detection system agreed in writing. |
| F2 | Site and information survey | Collect the facts about the building, the existing system and the environment. | Survey report reviewed; open data listed. |
| F3 | Concept design | Choose the system architecture, detector technologies, zoning, notification strategy and interfaces. | Concept report approved by the client and, when needed, the authority. |
| F4 | Detailed design | Calculations, layouts, schematics, specifications, C&E matrix, bill of quantities. | Issued for tender or for construction, signed by the EoR; the authority's approval when required. |
| F5 | Procurement | Tender, evaluate, award, review vendor documents. | Orders placed; vendor documents approved. |
| F6 | Installation support | Review of the installation against the design, RFIs, changes, as-built redlines. | Installation complete; inspection records. |
| F7 | Commissioning and acceptance | Test everything, integrate, accept. | Installation and commissioning certificates; authority acceptance. |
| F8 | Handover | Deliver the as-built dossier, records, training, the logbook and the maintenance contract. | Handover certificate. |
| F9 | Operation and maintenance | Periodic inspection, testing and servicing; modifications; false-alarm management. | Continuous: records and certificates up to date. |

## 4. Activities common to every fire detection project

For each activity: inputs, work, calculations, deliverables and disciplines.

### B1. Requirements and design basis (F0, F1)
- **Inputs:** client brief, occupancy and use, fire strategy and risk assessment (or the need to develop them), insurer requirements, authority requirements, standards to apply, existing systems, budget and schedule.
- **Work:** record the objectives (life safety, property, business continuity), the protection level (for example only escape routes, all areas, special risks), the evacuation strategy (simultaneous, phased, staged, stay-put), the response (who receives alarms, the ARC, the fire brigade), and the constraints; separate requirements, wishes and assumptions **[EP]**.
- **Deliverables:** fire detection design basis (standards, protection level, zoning principles, interfaces, notification strategy, power and monitoring philosophy, acceptance criteria); assumption register; authority consultation record.
- **Disciplines:** fire engineering (lead), electrical, architecture, client, authority.

### B2. Site and information survey (F2)
- **Inputs required from the site and the building:** floor plans, sections and reflected ceiling plans; for each space: use, ceiling height and type (flat, sloped, beamed, coffered, raised floor and ceiling voids), partitions to the ceiling, ventilation and air-flow paths, temperature and humidity, dust, steam, cooking or smoking, vehicle exhaust, electromagnetic noise, vibration; hazards and stored materials; ignition sources; escape routes and exits; fire compartments and their ratings; shafts, risers, voids and plant rooms; existing fire alarm system (panels, protocol, loops, devices, condition, documentation); power supplies and cable routes; communications and network; the other systems to interface; access constraints and working hours; the authority's and insurer's documents **[EP]**.
- **Deliverables:** survey report with photographs and reflected-ceiling measurements; existing-system assessment; list of data still missing.
- **Disciplines:** electrical (lead), architecture, HVAC, fire engineering, HSE.

### B3. System concept (F3)
- **Work:** choose the architecture: conventional zones or addressable loops, one panel or networked panels, panel locations (fire brigade entrance, security room), repeater and mimic panels, the loop topology (closed loops with isolators so that a single short or open circuit does not blind a large area), redundancy (duplicated panels or networks, redundant power and communications), remote monitoring to an alarm receiving centre, and the integration level with the BMS and security; decide detector technologies by area (section B4), the notification strategy (sounders, beacons, voice evacuation), the zoning principle and the interfaces; compare alternatives on safety, false alarms, cost and maintainability **[EP]**.
- **Deliverables:** concept report with alternatives and the recommendation; system architecture diagram; preliminary equipment list; budget BOQ.
- **Disciplines:** electrical (lead), fire engineering, security/IT, client.

### B4. Detector selection and siting (F3, F4)
- **Detector types and typical use [EP]:**
  - Point smoke, optical (scattered light): general areas; slow smouldering and cooler fires; sensitive to dust and steam.
  - Point smoke, ionisation: fast flaming fires; used less and in some countries restricted for environmental reasons.
  - Multi-sensor (optical + heat, sometimes CO): reduced false alarms in difficult areas; flexible response by algorithm.
  - Point heat (fixed temperature, rate-of-rise, combined): kitchens, garages, boiler rooms, dusty or steamy areas where smoke detectors would false-alarm; slower and for property protection.
  - Optical beam smoke detector: large open spaces, atria, warehouses with high ceilings, where mounting point detectors is impractical.
  - Aspirating smoke detector (ASD, very early warning): data centres, clean rooms, high ceilings, areas with difficult access or strong air flow, cold stores; pipe network design is a calculation by the manufacturer's software.
  - Linear heat detection cable: conveyors, cable trays, tunnels, cooling towers, stacked storage.
  - Flame detectors (UV, IR, multi-IR, UV/IR): hydrocarbon and open-air hazards, fuel loading, hangars; line-of-sight, field of view and sensitivity are the design drivers.
  - Gas and CO detectors: where gas or toxic products are the hazard (battery rooms, car parks, boiler rooms); they are not a substitute for fire detection.
  - Video smoke and flame detection: very large or outdoor spaces; the performance claims are specific to the product.
- **Selection criteria:** expected fire type and growth, ceiling height, environment (dust, humidity, temperature, corrosion, air flow), false-alarm risk, response time required, ATEX zones, maintenance access, certification of the product (EN 54 parts or the listing of the adopted standard) **[EP; OD: the protection level and the standard]**.
- **Siting and spacing:** the coverage of a detector depends on its type, the ceiling height, the ceiling shape and the standard. Section 6 gives what was found; the principles are: all points of the protected area within the coverage radius; distance from walls and obstructions; extra detectors under beams, in voids, in shafts and ducts; detectors on both sides of partitions that reach the ceiling; avoid positions in the path of supply air or near diffusers; stratification in high spaces **[EP]**.
- **Deliverables:** detector selection report with the reasons; device layouts per floor (plans with detector, MCP, sounder and beacon symbols and addresses); detector schedule; special-area designs (ASD pipe layouts, beam positions, flame detector coverage).
- **Disciplines:** electrical (lead), fire engineering, architecture (ceilings), HVAC (air flow), mechanical (hazards).

### B5. Manual call points and notification (F3, F4)
- **Manual call points:** at exits and along escape routes, so that a person does not have to walk more than the travel distance the standard gives to reach one; at a mounting height and with protection against accidental operation as the standard gives; accessible for people with disabilities **[EP; values from the standard, section 6]**.
- **Audible notification:** the sounder levels must be heard over the ambient noise in every occupied area, and be higher in sleeping areas; sound level is verified by calculation and by measurement at commissioning; speech intelligibility matters for voice evacuation **[EP; values section 6]**.
- **Visual notification:** beacons or strobes where people cannot hear or in noisy areas and where the standard or the accessibility rules require; coverage is by tables of the standard **[EP; values not obtained]**.
- **Voice evacuation:** pre-recorded and live messages, zones, priorities, speaker spacing, intelligibility (STI) and the interface with the fire alarm panel **[EP]**.
- **Deliverables:** notification design (device layout, circuits, levels), sound level calculation, notification circuit schedules.
- **Disciplines:** electrical (lead), architecture, fire engineering, acoustics when voice evacuation.

### B6. Zoning and the cause-and-effect matrix (F3, F4)
- **Zones:** a detection zone is a geographic subdivision so that the location of a fire can be identified quickly; the limits of floor area and of search distance, and the rules for stairs, shafts and voids, come from the standard (not confirmed, section 6); in addressable systems the zone is a software grouping and each device has an address and a text.
- **Cause-and-effect (C&E) matrix:** a table that says what each input does to each output: which detector or MCP, in which zone, with what confirmation (single, two-device coincidence, verification delay, investigation time), triggers which notification (evacuate or alert stage), which signals to the authority and which interface actions (HVAC shutdown, damper closure, door release, lift recall, access control, pressurisation, extraction, shutdown of process, suppression release interface). The matrix is agreed with the fire engineer, the client, the HVAC and security teams and the authority; it is tested at commissioning, line by line **[EP]**.
- **Deliverables:** zone plan and zone schedule; C&E matrix; interface list with signal types (relay, loop module, network).
- **Disciplines:** fire engineering (lead), electrical, HVAC, security, client, authority.

### B7. Control panels, loops and networking (F4)
- **Panel:** certified control and indicating equipment with the number of loops, zones, outputs and inputs needed plus spare capacity; displays at the fire brigade entrance; the location is accessible and protected.
- **Loops:** the number of devices per loop and the cable length and resistance are limited by the manufacturer; loops are closed rings with short-circuit isolators placed so that a fault affects a limited number of devices and not more than one zone or compartment as the standard asks; device addresses and the loop schematic are documented; spare capacity is kept **[EP; limits are vendor-specific, not obtained]**.
- **Networking:** several panels connected over a network with the redundancy, the supervision and the event propagation defined by the manufacturer; the network cabling and its routing are in the design; segregation from the building IT network and cybersecurity of any IP connection **[EP]**.
- **Redundancy and availability:** duplicated critical components (panel, power, network) in critical infrastructure; supervision of every circuit (open, short, earth fault); the "fault" and "disablement" indications **[EP]**.
- **Monitoring:** transmission of fire and fault signals to an alarm receiving centre or the brigade through supervised paths (dual-path where required); event logs; remote access with security **[EP]**.
- **Deliverables:** panel and loop schedule; loop schematics and riser diagram; network diagram; device address list; programming specification (C&E).
- **Disciplines:** electrical (lead), IT, security, manufacturer.

### B8. Power, cabling and calculations (F4)
- **Power supply:** mains supply with a battery that keeps the system in standby for the required time and then able to sound the alarm for the required time; the capacity is a calculation from the standby and alarm currents, the durations and an ageing and temperature factor **[EP; section 6]**; chargers supervised; a separate, protected circuit for the fire alarm supply, with isolation labelled.
- **Cabling:** fire-resistant cables where the standard or the strategy asks for the circuits to survive a fire (notification circuits and critical loops), segregation from other circuits, mechanical protection, routes that avoid high-risk areas, cable supports with the same fire resistance, cable sizing for the loop resistance and the notification circuit drop **[EP]**.
- **Calculations (the list):** battery capacity; notification circuit voltage drop against the panel's output and the appliance's minimum voltage; loop checks (devices, length, resistance, capacitance) against the manufacturer's limits; sound level at the farthest listener; detector count and layout per space; ASD pipe network; beam detector range; flame detector coverage; the load on the mains supply.
- **Deliverables:** power and battery calculation; voltage-drop calculation; loop calculation; sound level calculation; cable schedule; wiring diagrams; specification of cables and supports.
- **Disciplines:** electrical (lead), manufacturer.

### B9. Documentation (all phases)
- **Work:** manage the document register and revisions; use the standard's symbols; name the design person; issue only reviewed documents; keep the calculation and drawing sets consistent.
- **Deliverables list:** design basis; concept report; detector selection report; layouts; zone plan; loop and riser diagrams; panel schedule; device schedule; C&E matrix; interface list; calculations (battery, voltage drop, loops, sound); cable schedule; specifications; data sheets; BOQ; RFQ; vendor drawings; installation, commissioning and test procedures; record of completion; as-builts; maintenance plan; logbook template.

### B10. Procurement (F5)
- **Work:** equipment packages (panel and devices, notification, cables, installation); technical specification; data-sheet requirements including the certification of every product; RFQ with commercial terms supplied by the client; bid comparison line by line; approval of the vendor's drawings and calculations; factory tests when specified **[EP]**.
- **Deliverables:** specifications; data sheets; BOQ; RFQ package; bid evaluation; vendor document review records.

### B11. Installation support (F6)
- **Work:** constructability review before issue; coordination with the other trades (ceilings, ducts, sprinklers, lighting); inspections against the drawings (device positions, labelling, cable routes, fire stopping of penetrations); RFIs and changes with impact on the design; as-built redlines; protection of devices from dust during the works and the management of false alarms during the construction **[EP]**.
- **Deliverables:** constructability review; RFI log; inspection records; change records; as-built redlines.

### B12. Commissioning and acceptance (F7)
- **Work:** commissioning plan and procedures written before the end of installation; pre-commissioning checks (cable insulation and continuity, loop resistance, polarity, supply, battery); device-by-device tests (detector response with the appropriate test method, MCP operation, sounder levels, beacon operation); panel functional tests (fault conditions: open, short and earth faults, power failure, battery operation, disablement); every line of the C&E matrix; interfaces with HVAC, doors, lifts, pressurisation, suppression and voice; transmission to the ARC; sound level measurement at the farthest points; a soak period and the handling of the false alarms of that period; the authority's witness; the record of completion and the certificates **[EP]**.
- **Deliverables:** commissioning plan; test procedures; test records and forms; sound level measurements; C&E test record; interface test record; punch list; installation certificate, commissioning certificate and record of completion; authority acceptance.
- **Disciplines:** commissioning (lead), electrical, installer, HVAC and others for interfaces, authority.

### B13. Handover (F8)
- **Work:** as-built drawings and calculations, device and address lists, the programming backup, manuals and certificates, the logbook, training of the responsible person and the operators, the maintenance contract, the spare parts list, the false-alarm management procedure.
- **Deliverables:** as-built dossier; O&M manual; logbook; maintenance plan; training records; handover certificate.

### B14. Operation and maintenance (F9)
- **Work:** periodic inspection and testing by competent persons at the intervals the standard and the authority give (daily and weekly user checks, periodic servicing, annual full test; the NFPA 72 chapter 14 and BS 5839-1 intervals were not obtained as numbers); recording of every event in the logbook; false-alarm investigation and root-cause fixes; management of changes to the building (new walls, ceilings, uses) that affect the detection; detector cleaning and replacement at the manufacturer's life; battery replacement; software and firmware updates with a change record **[EP; OD: intervals]**.
- **Deliverables:** periodic test records; servicing certificates; logbook entries; change records.

## 5. Project types

### 5.1 Comparison

| Topic | Office building | Warehouse | Industrial plant | Data centre | Shopping centre | High-rise building | Critical infrastructure |
|---|---|---|---|---|---|---|---|
| Typical protection objective | Life safety, escape routes and all occupied areas | Property protection and life safety; stored goods | Life safety, process safety and asset protection | Business continuity and asset protection; earliest possible warning | Life safety of crowds; large volumes | Life safety with phased evacuation and firefighter operations | Continuity of service; protection of critical assets |
| Detector choice | Optical or multi-sensor smoke; heat in kitchens and plant rooms | Beam detectors or ASD for high ceilings; heat or linear cable in storage racks | Smoke, heat, flame, linear heat, gas by area; hazardous-area (ATEX) certified devices | ASD (very early warning) with point detectors in rooms and voids; separate detection in floor and ceiling voids | Smoke detectors in malls with high atria: beam or ASD; heat in food courts; per-unit detection in tenant spaces | Smoke in rooms and corridors; detection in stair lobbies, lift lobbies, shafts and plant rooms | Redundant, diverse detection; ASD, multi-sensor, flame by hazard |
| Zoning | By floor and compartment | By storage block, mezzanine, racks | By process area and hazard | By room, void and cooling aisle | By unit and by common area; smoke zones | By floor and compartment; stair zones | By critical area and system |
| Notification | Sounders and beacons; voice for large floors | Sounders loud enough over machinery; beacons | Sounders and beacons with hazard-area types; voice and plant-wide paging | Alarm to the operators first (staged response), sounders and voice per policy | Voice evacuation with intelligibility; staged evacuation by zone | Voice evacuation, phased evacuation by floors, fire brigade communication | Staged response; operator and brigade alerting |
| Interfaces | HVAC shutdown, lifts recall, door release, access control | Smoke vents, sprinkler flow switches, door closers, process shutdown | Process shutdown, emergency stop, ventilation, gas isolation, suppression release | Pre-action or gas suppression release interface, HVAC and power shutdown, doors, BMS | Smoke extraction, shutters, escalators, lifts, doors, tenant systems | Smoke control and pressurisation, lift recall, firefighter lifts, BMS, helipad | Plant control system, power isolation, security, ventilation |
| Special design drivers | Open-plan ceilings, voids, partitions | Ceiling height, stratification, racking, air flow | Hazardous areas, harsh environments, intrinsic safety, explosion-proof | Air flow, very high sensitivity, false-alarm cost, redundancy | Volume, crowds, many tenants, evacuation time, visual and audible coverage | Height, stack effect, riser fire stopping, firefighter control room, network of panels | Redundancy, supervision, fail-safe, cyber, segregated power and communications |
| Redundancy and monitoring | Normal | Normal | Higher for process areas | Dual panels or networks common; remote monitoring | Networked panels; ARC | Networked panels with supervised networks; ARC | Full redundancy; multiple signalling paths |

### 5.2 Notes by type
- **Office building [EP]:** the main design work is the siting in open-plan areas, in ceiling and floor voids, in lift lobbies and stairs, the zoning by floor and compartment, the interfaces with HVAC and lifts, and the evacuation messages; false alarms from cooking and smoking areas, and from cleaning and construction dust, are the usual problem.
- **Warehouse [EP]:** a high ceiling makes point detectors ineffective because of stratification and access: beam detectors or ASD are common; in racks, detection at rack levels or linear heat cable may be needed; air flow from heaters and doors affects detection; the interface with the sprinkler system is the common mix (detection of the sprinkler flow, not the release, in this workstream).
- **Industrial plant [EP]:** the process hazards decide the detector types; hazardous-area classification requires certified equipment and wiring methods; flame and gas detectors, linear heat, and harsh-environment housings; the interface to the process shutdown and the plant emergency shutdown logic is a safety system matter with its own standards (not covered here).
- **Data centre [EP; vendor sources]:** very early warning smoke detection with aspirating detectors in the rooms and in the voids, with a staged response (alert, action, fire) and the interface to the gas suppression or pre-action systems and to the power and HVAC shutdowns; the false-alarm cost is high; two sources name NFPA 75, NFPA 76 and TIA-942 (vendor text, not verified); lithium-ion battery rooms may need off-gas detection.
- **Shopping centre [EP]:** large volumes and atria (beam or ASD), many tenants with their own spaces, voice evacuation with intelligibility, staged evacuation, smoke extraction and shutter interfaces, and coordination of the tenants' fit-out work with the base system.
- **High-rise building [EP]:** phased or staged evacuation by floor groups, communication with the fire brigade (firefighter telephone, control room), networked panels with supervised redundancy, detection and control of smoke in shafts, lifts and stairs, pressurisation interfaces, fire stopping of the risers, and the control of the stack effect on detection.
- **Critical infrastructure [EP]:** continuity first: duplicated panels and networks, supervised paths to the monitoring centre, segregated and redundant power, diverse detection technologies, cybersecurity, strict change control, and long-term maintenance and obsolescence plans.

## 6. Technical annex: calculations and criteria (all Research-Derived, Pending Verification)

This annex collects what the research found and what was implemented in the Harness (`epc_fire_detection`). **Everything in it is [RD]**: no primary standard was read (NFPA 72, BS 5839-1, EN 54-14 and the EN 54 parts were not accessible); the numbers come from secondary pages (trade magazines, installer and manufacturer guides, fire department bulletins, authority examples) and some are older editions. A person verifies every value against the edition in force. Section 6.7 lists what was not obtained.

### 6.1 Detector coverage and layout
- **NFPA 72 point smoke detector (secondary):** nominal spacing 30 ft (9.1 m) and a maximum distance from any point to a detector of 0.7 times the spacing on a smooth flat ceiling (so about 900 sq ft per detector); a detector within half the spacing of the walls when the walls reach into the top part of the ceiling height. The clause numbers of the snippets disagree.
- **BS 5839-1 (older editions, secondary):** smoke detector horizontal radius 7.5 m on a flat ceiling (about 112 sq m as a square); heat detector radius 5.3 m (about 56 sq m); maximum ceiling height 9.0 m for a class A1 heat detector and 7.5 m for other fixed-temperature classes. The 2025 edition is reported in force since 30 April 2025 and was not read.
- **Conflict:** a claim of 80 sq m for smoke detectors under EN 54-14 was not confirmed and conflicts with the 112 sq m above.
- **Method:** for a rectangular room, the smallest regular grid of `nx` by `ny` detectors such that the half diagonal of each cell (the farthest point from its detector) does not pass the radius and, when the standard gives it, the cell area does not pass the area; detectors at the centre of the cells. Corridors, beams, sloped and high ceilings, obstructions and air flow are not modelled **[EP method, RD values]**.
- **Implemented:** `epc_fire_detection.coverage_rule`, `room_grid`, `max_distance_to_detector`.

### 6.2 Manual call points [RD]
BS 5839-1 (an older guide, secondary): maximum travel distance 45 m, 25 m in high-hazard areas and where a wheelchair user may operate it; frangible element at 1.4 m plus or minus 200 mm. The NFPA 72 travel distance and mounting height were not found. Not implemented as a calculation; recorded in the reference data.

### 6.3 Power supply and battery [RD]
- **Durations (secondary):** NFPA 72: 24 h of standby followed by 5 min of alarm (15 min for voice systems); older editions 60 h of standby. The EN 54-4 / BS 5839-1 durations were not confirmed.
- **Formula [EP]:** capacity C = (I_standby T_standby + I_alarm T_alarm) k, with k the ageing and temperature factor (at least 1). The value of k was **not found**: it is an input.
- **Implemented:** `epc_fire_detection.battery_capacity_ah`.

### 6.4 Notification circuit voltage drop [RD]
- **Formula [EP]:** dU = I rho 2 L / S (two conductors, copper rho near 0.0175 ohm mm2/m at 20 C) and the check against the voltage budget.
- **Budget example (an authority's guidance, secondary):** 20.4 V at the panel output with a depleted battery, 16.0 V minimum at the appliance, so 4.4 V allowable, with 10 % spare; another state rule asks for under 3 V at the end of the line. The "usual NFPA 72 allowable drop" was not stated in any source. The project gives the panel and appliance voltages.
- **Implemented:** `epc_fire_detection.voltage_drop`, `max_length_m`.

### 6.5 Addressable loop limits [RD: not obtained]
The number of devices per loop, the cable length, the loop resistance and the capacitance are manufacturer-specific and were not found. The loop check compares the project's values with the manufacturer's limits given as inputs. **Implemented:** `loop_check`.

### 6.6 Audibility [RD]
- **Requirement (secondary, sleeping areas under an older NFPA 72 edition):** at least 15 dB above the average ambient, or 5 dB above the maximum ambient, or 75 dBA, whichever is greater, at the pillow, with the 520 Hz low-frequency signal. A 90 dBA maximum was not confirmed. **BS 5839-1 (secondary):** a rule of thumb of 65 dB(A) (60 in small spaces and stairwells); the 75 dB(A) at the bed head and the 5 dB above ambient were not confirmed.
- **Level at a distance [EP]:** free-field spherical spreading, L(d) = L(1 m) - 20 log10(d), that is 6 dB per doubling of the distance; the walls, doors and room acoustics are not modelled. The distance for a required level is the inverse.
- **Implemented:** `level_at_distance`, `distance_for_level`, `required_level_db`, `audibility_check`.

### 6.7 What was not obtained, and where it lands in the process
EN 54-14 coverage areas and radii by height and slope, heat classes A2 and B, smoke above 10 m; NFPA 72 heat spacing, beam, joist, sloped, peaked and high-ceiling rules and corridor rules beyond one example; ASD pipe spacing; the strobe candela tables and the EN 54-23 categories; the zone area and search distance limits; the test and maintenance intervals as numbers; the EN 54-4 power durations; loop limits; the Argentine detection-specific rules (Decreto 351/79 Annex VII, articles 160 to 187, was located but not read; the IRAM standards named by secondary sources were not verified); ISO 7240, IEC 60839 and FM Global were not researched. They are inputs of the project or items for the owner to supply as text **[OD]**.

### 6.8 Where these calculations sit in the project
| Calculation | Phase | Needs | Feeds |
|---|---|---|---|
| Detector layout per room | F3 (estimate), F4 | Reflected ceiling plans, heights, detector technology, standard | Device layouts, detector count, BOQ, specification |
| Zone areas | F3, F4 | Layout, the standard's limits | Zone plan, panel and loop sizing |
| Battery capacity | F4 | Device currents from data sheets, durations | Power supply specification, panel sizing |
| Notification circuit drop | F4 | Appliance currents, cable lengths and sections | Cable schedule, circuit splitting |
| Loop checks | F4 | Manufacturer's limits, device counts, lengths | Loop schematic, panel and loop schedule |
| Audibility | F4, F7 | Ambient noise, sounder data, plans | Sounder layout, commissioning acceptance levels |

## 7. Engineering deliverables by phase

| Phase | Calculations and studies | Drawings and models | Reports and memoranda | Specifications, datasheets, BOQ, RFQ | Records |
|---|---|---|---|---|---|
| F0 | None | Site sketch | Brief | None | Meeting minutes |
| F1 | Review of the fire strategy and risk assessment | None | Fire detection design basis; authority consultation | None | Assumption register |
| F2 | Reflected-ceiling and environment analysis | Survey sketches, existing system plans | Site survey report; existing system assessment | None | Survey records, photographs |
| F3 | Detector count per area; battery and circuit order of magnitude | Concept layouts; architecture diagram; zone sketches | Concept report; alternatives comparison | Equipment shortlist; budget BOQ | Decision log |
| F4 | Layouts per room; zone areas; battery; voltage drops; loop checks; audibility; ASD, beam and flame designs | Device layouts; zone plans; loop and riser diagrams; panel schematic; C&E matrix; wiring diagrams; cable routes | Design report; calculation memoranda | Specifications; data sheets; BOQ with quantities; RFQ packages | Design review record; transmittal |
| F5 | Technical bid evaluation | Vendor drawings review | Bid comparison; vendor document review | Final specifications; inspection and test plans | RFQ log; award records |
| F6 | Change impact calculations | As-built redlines | RFI answers; inspection and non-conformity reports | Revised specifications when changed | RFI log, site instructions |
| F7 | Sound level measurements; test calculations | As-built schematics | Commissioning report; interface test report | None | Test records and forms; punch list; installation and commissioning certificates; record of completion |
| F8 | As-built update of calculations | As-built drawings | As-built dossier; O&M manual | Spare parts list | Handover certificate; logbook; training records |
| F9 | Recalculation for changes | Updated drawings | Periodic test reports; change reports | Maintenance contract scope | Periodic test records; servicing certificates; logbook entries |

## 8. Discipline mapping

P performs; R reviews and approves; C is consulted; I informed.

| Activity | Fire engineering | Electrical | Architecture | HVAC / smoke control | Mechanical / process | Security / IT / BMS | HSE | Procurement | Installer | Commissioning | Authority |
|---|---|---|---|---|---|---|---|---|---|---|---|
| B1 Requirements and design basis | P | P | C | C | C | C | C | I | I | I | R |
| B2 Site survey | C | P | P | P | C | C | P | I | C | I | I |
| B3 Concept | C | P | C | C | I | C | I | C | I | I | R |
| B4 Detector selection and siting | C | P | P | P | C | I | I | C | I | I | R |
| B5 MCP and notification | C | P | P | I | I | C | I | C | I | I | R |
| B6 Zoning and C&E | P | P | C | P | C | P | C | I | I | C | R |
| B7 Panels, loops, networking | I | P | I | I | I | P | I | C | C | C | I |
| B8 Power, cabling, calculations | I | P | C | I | I | C | I | C | C | C | I |
| B9 Documentation | P | P | P | P | P | P | P | C | P | P | I |
| B10 Procurement | I | P | I | I | I | C | C | P | I | C | I |
| B11 Installation support | C | P | C | C | C | C | P | C | P | C | I |
| B12 Commissioning | C | P | I | P | P | P | P | I | P | P | R |
| B13 Handover | C | C | I | I | I | C | C | I | P | P | I |
| B14 O&M | C | C | I | C | C | C | C | I | P | I | R |

## 9. Information the client must supply, and the site survey checklist

**From the client [OD]:** the brief and objectives; the fire strategy and the risk assessment (or the budget to develop them); the authority's and insurer's requirements and their contacts; the standards the client uses; occupancy, number of people, working hours and the presence of sleeping people; the evacuation strategy; the response organisation (security room, the ARC, the brigade); the existing systems and their documents; the building drawings (architecture, structure, HVAC, electrical, reflected ceiling plans); the interfaces wanted; the false-alarm tolerance; access and permit rules; the maintenance organisation; the client's technical standards; the budget and schedule.

**From the site survey [EP]:** per space: use and hazards; ceiling height, shape and type; partitions and voids; air flow and ventilation; environment (temperature, humidity, dust, steam, corrosion, vibration, electromagnetic noise); ambient sound level (measured); escape routes and exits; fire compartments; shafts and risers; panel and equipment room candidates (access, ventilation, space); mains supply and cable routes; existing devices and cables (type, condition, protocol, loops); network availability; access constraints. Photographs of ceilings and routes.

## 10. Gap analysis against the Harness

State of the Harness as read from the repository on 2026-11-30. The fire protection discipline existed only as a skeleton (`config/disciplines/fire_protection.json`, a planned lead agent, no engines, no pipeline). Today it has one engine, `epc_fire_detection`, built from the research above.

### 10.1 Fully supported today
Nothing of the process is supported end to end. The generic platform services apply (project workflow, findings, document rendering, transmittal, BOQ and RFQ engines, the norm-record and review flow), but no fire detection pipeline stage uses them yet.

### 10.2 Partially supported
- **The calculation foundation (`epc_fire_detection`):** detector grid per rectangular room with a coverage rule per standard and detector type, zone areas against a limit, battery capacity, notification circuit drop and length, loop checks against the manufacturer's limits, audibility, and the calculation memorandum as data; 20 tests; every value Research-Derived.
- **Generic services:** BOQ and RFQ engines exist for the electrical board; they do not know fire detection devices.

### 10.3 Missing
- **Process level:** the fire strategy and risk basis as structured inputs; the design basis; the requirements and assumption registers; the F0 to F9 lifecycle.
- **Inputs:** a data model of spaces (use, ceiling height and type, voids, environment) and of the building (compartments, escape routes, risers); import of reflected ceiling plans and DXF of floors; the existing system record.
- **Design:** detector selection logic by environment and hazard; special ceilings, corridors, ASD pipe network, beam and flame detectors; manual call point placement along escape routes; sounder and strobe placement and coverage; voice evacuation design; zoning rules; loop and panel sizing, loop topology and isolators; networking and redundancy; the cause-and-effect matrix and the interface list; fire-resistant cable rules and routes.
- **Drawings and documents:** device layouts on the plans with symbols and addresses; riser and loop diagrams; the panel and device schedules; the C&E matrix document; specifications and data sheets of detection equipment; BOQ and RFQ of detection devices; the design report.
- **Equipment data:** catalogues of detectors, panels, MCPs, sounders and strobes with certification and electrical data (current, voltage) from manufacturers; the Harness holds only electrical catalogues.
- **Commissioning, handover and maintenance:** test procedures and forms, the record of completion, certificates, the logbook, maintenance schedules and false-alarm management.
- **Standards data:** the standards as extracted tables (NFPA 72, BS 5839-1, EN 54-14, the Argentine rules), with their review.
- **Other detection technologies and special areas:** hazardous-area devices, gas detection, linear heat detection, video detection.
- **Suppression interface and process shutdown:** only as signals; the suppression workstream is later.

### 10.4 Research-Derived (implemented, pending verification)
The coverage values (NFPA 72 smoke from the spacing and the 0.7 factor; BS 5839-1 smoke 7.5 m and heat 5.3 m radii and the heat height limits), the manual call point values (BS 5839-1), the NFPA 72 durations, the notification circuit voltage example, the audibility requirements (NFPA 72 sleeping area, BS 5839-1 rule of thumb), and the formulas of the engine (grid layout, battery capacity, circuit drop, free-field sound level). Eight `pending` norm records point at the reference data.

### 10.5 Backlog changes (created in the BACKLOG as FDA items)
FDA-01 to FDA-18, classified in the BACKLOG: the procedure, the process level, inputs, design, drawings, documents, equipment data, commissioning and maintenance, standards extraction, and the verification of the research values. The owner reviews the order and the classes.

## 11. Questions for the owner's review

1. Are the phases F0 to F9 and their gates the right ones for the company?
2. Which standard set is the reference for detection in Argentina for the company's projects (NFPA 72, EN 54 with BS 5839-1 or CEN/TS 54-14, local rules) and which edition?
3. Which authority and insurer requirements recur, and can the company supply their documents (Decreto 351/79 Annex VII, provincial and municipal fire codes)?
4. Does the company develop the fire strategy and the risk assessment, or receive them from a fire engineer?
5. Which detector technologies and manufacturers does the company normally specify, and can it supply catalogue data (certified devices with currents)?
6. Which project types are the priority for the first pipeline (office, warehouse, industrial, data centre, shopping centre, high-rise, critical infrastructure)?
7. How are the cause-and-effect and the interfaces documented today, and which format should the Harness produce?
8. Which deliverables are issued at each phase to the client and to the authority (section 7 is a proposal)?
9. Who is the engineer of record for fire detection design, and who signs the commissioning?
10. When suppression starts as a workstream, which interfaces from detection should already be defined?

## Appendix: standards named (leads to verify; none was read as text)

NFPA 72 (National Fire Alarm and Signaling Code; chapter 7 documentation, chapter 14 inspection, testing and maintenance), NFPA 101, NFPA 170 (symbols), NFPA 75 and NFPA 76 (data and telecommunications), TIA-942; BS 5839-1 (non-domestic premises; the 2025 edition is reported in force since 30 April 2025), BS 7273 series (actions on alarm); CEN/TS 54-14:2018 (planning, design, installation, commissioning, use and maintenance: guidance, not a certifiable product standard), EN 54-2 (control and indicating equipment), EN 54-4 (power supplies), EN 54-7 (point smoke detectors); other EN 54 parts, ISO 7240, IEC 60839 and FM Global were not verified. Argentina: Ley 19587 and Decreto 351/79 Annex VII (articles 160 to 187), provincial and municipal fire codes, and IRAM standards named in secondary sources (3501, 3619, 3597, not verified). Research basis: `docs/governance/RESEARCH_FIRE_DETECTION.md`.
