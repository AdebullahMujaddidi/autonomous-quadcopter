# Bring-up and debugging

| Observation | Diagnostic work recorded | Outcome / limit |
|---|---|---|
| PreArm: RC not found; radio telemetry present but channel bars zero | Checked receiver voltage, UART TX/RX wiring, CRSF and serial configuration, channel response | Early adjustments did not resolve it at the time; later AUTO arming is recorded, exact corrective change not established |
| Compass not healthy / variance | Checked sensor status and calibration | Final fix not retained |
| Battery low or below arming voltage | Reviewed pre-arm voltage warning | Final fix not retained |
| GPS and logging warnings | Reviewed GPS status and log warnings | GPS fix reported in development; exact final settings unknown |
| FPV black/static video | Checked camera power/LED and video symptoms | Final cause and resolution not retained |
| Motor and accelerometer tests | Used Mission Planner during setup | Reported successful |

One log shows a forced disarm during the first AUTO attempt and a non-forced disarm after the next attempt reached its return-to-launch command. The log does not establish the cause of the first interruption or identify the change that cleared the earlier pre-arm warnings. The team subsequently completed the flight assessments.

A future revision should capture the actual error, the change made, the retest result and the configuration revision for each incident. Avoid filling a missing fix with an assumed explanation.
