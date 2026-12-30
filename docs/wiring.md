# Wiring and integration

![Receiver with four leads](../assets/elrs-receiver.jpg)

The receiver shown is the EP2 used during bench integration. The four leads are visible; the photograph alone does not establish their pin functions. No wire color is treated as proof of voltage, polarity or direction.

| Connection | Observed design | Verification limit |
|---|---|---|
| Pilot transmitter → receiver | RadioMaster Pocket to 2.4 GHz ELRS receiver | Radio link observed during development |
| Receiver → flight controller | CRSF over UART | Earlier troubleshooting checked TX/RX and receiver power; final pin map unavailable |
| GPS/compass → flight controller | Navigation module and heading sensor | Final port assignment unavailable |
| Flight controller → ESCs/motors | Four motor outputs, Quad X | Motor test reported successful |
| Companion computers → flight system | Orange Pi and Raspberry Pi worked with during development | Exact models, final flight computer, protocol and wiring not confirmed |

Before reusing the setup, consult the correct manufacturer's pinout for each actual board and confirm supply voltage and signal levels. No configuration files or unverified wiring diagrams are included.
