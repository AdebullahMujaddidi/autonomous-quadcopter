# System architecture

The team integrated a Quad X airframe, a Matek flight controller, four motors with ESCs, GPS/compass, and a 2.4 GHz control link. The team used Raspberry Pi for the final AI-assisted landing. Orange Pi was also used in related mission development outside the course scope. The control link sends receiver input to the flight controller; ArduCopter manages flight modes and actuator outputs. Mission Planner was used for setup and telemetry. The team completed AI-assisted takeoff and landing. The exact Raspberry Pi model, algorithm, interfaces, dependencies and code are not established here.

## Retained evidence

- Earlier development records identify ArduCopter V4.7.1 and a MatekF405-TE firmware target; the available later DataFlash files identify V4.7.2 and the same firmware target.
- The earlier physical-board identification was F405-WMO, which conflicts with the target name. Verify the board marking before choosing any firmware.
- Earlier serial troubleshooting used ELRS 4.1.0 and CRSF/UART. The exact final parameter configuration is unavailable.
- The course outcome was team-tested; I flashed the controller and contributed to integration and troubleshooting.

## Setup record

This is an outline of what was done, not instructions to reproduce the aircraft without the missing course files. With propellers removed and power isolated for wiring checks, identify the physical controller and suitable firmware target, connect the receiver and navigation sensors according to their own board documentation, check radio channel response and calibrated sensors, and review pre-arm status in Mission Planner. Confirm the correct motor numbering and direction using a safe bench setup. No pin mapping, voltage or flight-ready setting is supplied because the final verified wiring and configuration are not available.

Only review autonomous flight commands in a controlled, supervised test environment after the vehicle passes its normal safety checks. Do not disable pre-arm protections to clear diagnostic messages. Exact AI software setup cannot be reproduced from the available files.
