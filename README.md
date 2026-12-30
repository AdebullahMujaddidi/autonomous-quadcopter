# Autonomous Quadcopter

A team-built ArduPilot quadcopter that completed an autonomous waypoint mission and AI-assisted takeoff and landing assessments at UC Irvine.

**Complete | Bench tested and flight tested | EECS 195**

<img src="assets/completed-quadcopter.jpg" alt="Assembled quadcopter with numbered motor arms, GPS mast and RadioMaster transmitter" width="800">

*Assembled aircraft with numbered motor arms, navigation module and radio controller.* [Build photographs and integration details](docs/gallery.md)

## Results

**My role:** I assembled and integrated the aircraft with the team, installed and configured ArduPilot firmware, and worked through receiver, UART, calibration and pre-arm issues. Our team worked with both Orange Pi and Raspberry Pi during development.

| Result | Evidence |
|---|---|
| Autonomous waypoint mission | Completed |
| AI-assisted takeoff and landing | Completed |
| Logged AUTO attempts in one recording | 2 |
| Second attempt: armed duration | 28.07 s (not airborne duration) |
| Second attempt: command sequence | Takeoff → 3 waypoint commands → return-to-launch |
| Second attempt: final disarm | Not flagged as forced in the log |

![Flight command timeline extracted from the original DataFlash recording](results/mission-timeline.png)

The first attempt ended with a forced disarm. The second proceeded through the return-to-launch command and disarmed without the forced flag.

## System

```mermaid
flowchart LR
    TX["RadioMaster Pocket"] -->|"2.4 GHz ELRS"| RX["EP2 receiver"]
    RX -->|"CRSF / UART"| FC["Matek flight controller / ArduCopter"]
    GPS["GPS + compass"] --> FC
    SBC["Orange Pi / Raspberry Pi (development)"] -. "Final interface unconfirmed" .-> FC
    GCS["Mission Planner"] <-->|"Telemetry / configuration"| FC
    FC --> ESC["ESCs"]
    ESC --> M["4 motors"]
```

| Part | Function |
|---|---|
| Matek F405 flight controller | Runs ArduCopter; final log identifies MatekF405-TE firmware |
| RadioMaster Pocket + Happymodel EP2 | 2.4 GHz radio control; CRSF serial connection |
| GPS and compass | Navigation / heading |
| Four motors and ESCs | Quad X actuation |
| Orange Pi and Raspberry Pi | Companion computers worked with during development; final flight configuration unconfirmed |
| Mission Planner | Ground configuration and telemetry |

## Inspect the results

From the repository root, with Python installed:

```sh
python -m pip install -r requirements.txt
python src/plot_mission.py
python -m unittest discover -s src -p 'test_*.py'
```

The script reads the sanitized event file, checks the sequence and regenerates the timeline. It does not connect to or control a drone. See [architecture](docs/architecture.md), [wiring](docs/wiring.md), [test log](docs/test-log.md) and [troubleshooting](docs/troubleshooting.md).

## What broke and how I approached it

During bring-up, the flight controller reported `PreArm: RC not found` even while radio telemetry was present and the channel bars showed no input. Compass health/variance, battery voltage, GPS and logging warnings also appeared. I checked the receiver power, UART wiring, telemetry and radio channel response, then worked through configuration and calibration with the team. The motor test and accelerometer calibration succeeded during development. The later log contains actual arming and AUTO command events, but does not identify which change resolved the earlier arming issue. See the [debug record](docs/troubleshooting.md).

## Next steps

- Document the team’s companion-computer interfaces and AI method when the relevant project records are available.
- Record waypoint position error and landing accuracy with a defined reference; do not infer either from command announcements.
- Export a sanitized final parameter set and retain versioned wiring records.

## Limitations

The 28.07 s interval is armed time, not airborne time. The log records commands, not waypoint accuracy or landing position; course mission completion is a separate team outcome. The exact controller variant, Orange Pi and Raspberry Pi models, which computer ran the final AI-assisted flight, final wiring and parameters, and definitive fixes for the early warnings are not documented here. This is an engineering record, not a flight-ready firmware distribution.

## Credits

EECS 195 is a UC Irvine team course project. The team assembled, integrated and flight-tested the aircraft. My contribution is described above; no claim is made that I wrote ArduPilot or independently developed the whole vehicle. ArduPilot and Mission Planner are third-party software. The approved photographs and sanitized results are included with permission. Graded solutions, raw flight logs and the team’s companion-computer software are not distributed.

AI assisted with the offline flight-log visualization, tests and portfolio documentation. These tools analyze a sanitized recording extract; they do not control the aircraft.
