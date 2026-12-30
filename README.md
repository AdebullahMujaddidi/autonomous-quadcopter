# Autonomous Quadcopter

A team-built ArduPilot quadcopter that completed an autonomous waypoint mission and a Raspberry Pi–based AI-assisted takeoff and landing assessment at UC Irvine.

**Complete | Bench tested and flight tested | EECS 195**

<img src="assets/completed-quadcopter.jpg" alt="Assembled quadcopter with numbered motor arms, GPS mast and RadioMaster transmitter" width="800">

*Assembled aircraft with numbered motor arms, navigation module and radio controller.* [Build photographs and integration details](docs/gallery.md)

## Results

The team completed both flight assessments. I installed the flight-controller firmware, worked on hardware integration and radio troubleshooting, and wrote the Raspberry Pi files used for AI-assisted takeoff and landing.

| Result | Evidence |
|---|---|
| Autonomous waypoint assessment | A− (student-reported grade) |
| AI-assisted takeoff and landing assessment | A (student-reported grade) |
| Logged AUTO attempts in one recording | 2 |
| Second attempt: armed duration | 28.07 s (not airborne duration) |
| Second attempt: command sequence | Takeoff → 3 waypoint commands → return-to-launch |
| Second attempt: final disarm | Not flagged as forced in the log |

![Flight command timeline extracted from the original DataFlash recording](results/mission-timeline.png)

The first attempt ended with a forced disarm. The second proceeded through the return-to-launch command and disarmed without the forced flag. Command announcements do not by themselves establish waypoint accuracy, landing position or flight duration. The successful assessment result is separately reported by the student.

## System

```mermaid
flowchart LR
    TX["RadioMaster Pocket"] -->|"2.4 GHz ELRS"| RX["EP2 receiver"]
    RX -->|"CRSF / UART"| FC["Matek flight controller / ArduCopter"]
    GPS["GPS + compass"] --> FC
    PI["Raspberry Pi / AI-assisted flight software"] -. "Flight command interface (details unavailable)" .-> FC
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
| Raspberry Pi | Hosts the AI-assisted takeoff and landing software |
| Mission Planner | Ground configuration and telemetry |

The exact physical controller variant, Raspberry Pi model, AI implementation and final parameter set are not preserved here. This is an engineering record, not a flight-ready firmware distribution.

## Inspect the results

From the repository root, with Python installed:

```sh
python -m pip install -r requirements.txt
python src/plot_mission.py
python -m unittest discover -s src -p 'test_*.py'
```

The script reads the sanitized event file, checks the sequence and regenerates the timeline. It does not connect to or control a drone. See [architecture](docs/architecture.md), [wiring](docs/wiring.md), [test log](docs/test-log.md) and [troubleshooting](docs/troubleshooting.md).

## What broke and how I approached it

The flight controller reported missing RC input, compass health/variance, battery voltage, GPS and logging warnings during bring-up. I checked the receiver power, UART wiring, telemetry and radio channel response, then worked through configuration and calibration with the team. The motor test and accelerometer calibration succeeded during development. The later log contains actual arming and AUTO command events; the exact change that resolved each early warning was not retained. See the [debug record](docs/troubleshooting.md).

## Next steps

- Recover my original Raspberry Pi files and document the interfaces and AI method.
- Record waypoint position error and landing accuracy with a defined reference; do not infer either from command announcements.
- Export a sanitized final parameter set and retain versioned wiring records.

## Credits

EECS 195 is a UC Irvine team course project. The team assembled, integrated and flight-tested the aircraft. My contribution is described above; no claim is made that I wrote ArduPilot or independently developed the whole vehicle. ArduPilot and Mission Planner are third-party software. The approved photographs and sanitized results are included with permission. Graded solutions, raw flight logs and unrecovered Raspberry Pi code are not distributed.

The analysis script processes a sanitized extract of the flight recording. Original flight software and graded submissions are not included.
