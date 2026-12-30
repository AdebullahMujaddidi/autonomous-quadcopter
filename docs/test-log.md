# Test record

## Observed results and provenance

| Claim | Source | Status | Ownership |
|---|---|---|---|
| Physical assembly and receiver integration | User photos IMG_1957 and IMG_1966; earlier drone class conversation | bench tested | team; individual integration contribution |
| ArduCopter V4.7.1 in earlier records; V4.7.2 and MatekF405-TE target in later log | Earlier conversation and DataFlash MSG records | bench tested | individual and team |
| RadioMaster Pocket / Happymodel EP2, 2.4 GHz ELRS and CRSF/UART, GPS/compass, four motors | User photographs and drone conversation | bench tested | individual and team |
| Flight controller flashed; receiver troubleshooting and motor/calibration checks | User's drone class conversation and confirmation | bench tested | individual and team |
| Autonomous waypoint mission completed | User confirmation, earlier December progress message | flight tested | team |
| AI-assisted takeoff and landing completed | User confirmation | flight tested | team |
| Two AUTO attempts, 15.02 s and 28.07 s armed; second progressed to RTL | DataFlash recording labeled 2026-12-05_20-49-21.bin | flight tested | team; offline event analysis |

The user supplied December 5, 2026 as the corrected filename date for logs whose filename clocks showed 1980. This is a filename label, not a verified device timestamp; original bytes were not modified. The source files are retained privately under their original names. Public results use relative elapsed time; no geographic positions, device identifiers, full messages or raw logs are included. The December 11 telemetry log is not used for performance claims.

Participant confirmation identifies Raspberry Pi as the companion computer used for the final AI-assisted landing. Orange Pi was also used in related mission development outside the course scope. Exact board models and interfaces are not documented. The Raspberry Pi identification is participant-reported, not independently established by the flight-log extract.

## Other records

The recording labeled 2026-12-05_13-47-54.bin contains four complete armed intervals (47.20, 6.00, 78.20 and 51.80 seconds); these are not independently established as flights. The recordings labeled 2026-12-05_13-53-20.bin and 2026-12-05_13-54-43.bin contain no ARM transitions. They are excluded from the chart.

## Event extraction

The included CSV is a limited extract of the first recording. ARM entries provide arming state, time in microseconds and the forced flag. MODE entries show AUTO (mode number 3); MSG entries announce mission items. For each attempt, subtract the arming time from the event time, divide microseconds by 1,000,000, and express time in seconds. Values are rounded to two decimal places. The final disarm flag is taken directly from ARM. The first run was interrupted by a forced disarm; the cause is not established.

The timings describe the armed interval, not time in the air. The data do not establish measured waypoint position error, landing error, vertical accuracy or the cause of the forced disarm. Mission completion is recorded as a team outcome, separate from the evidence in the logs.

## Reproduction of the analysis

Run the commands in the README. The original flight data are deliberately withheld for privacy; the sanitized event CSV is sufficient to reproduce the chart and calculated intervals.
