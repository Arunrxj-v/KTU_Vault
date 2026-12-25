# IOT AND APPLICATIONS (MRT414) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Moves from protocols to practice: Raspberry Pi interfaces and Python examples, then IoT security and privacy, and finally the layered architecture of a smart city.

## Raspberry Pi Interfaces
- **GPIO:** digital pins set as input or output; used for LEDs, buttons and simple sensors.
- **Serial (UART):** asynchronous TX/RX byte stream for GPS modules, XBee and console access.
- **SPI:** synchronous full-duplex master-slave bus with MOSI, MISO, SCLK and chip-select lines; fast; used for displays and ADC chips.
- **I2C:** two-wire (SDA, SCL) multi-drop bus with device addresses; slower, but many devices share it (sensors, EEPROM).

## Interfacing and Programming with Python
- `RPi.GPIO` or `gpiozero` exposes the pins:
  - **LED:** set the pin as output and toggle high/low with delays.
  - **Switch:** read input with pull-up/pull-down and debounce.
  - **Sensor:** read digital values or use I2C/SPI drivers.
  - **Serial:** `pyserial` for UART devices.
  - **SPI/I2C devices:** enable the interface on the Pi and use `spidev` or `smbus2`.
- **Example (LED blink):**
  ```
  import RPi.GPIO as GPIO, time
  GPIO.setmode(GPIO.BCM); GPIO.setup(17, GPIO.OUT)
  while True:
      GPIO.output(17, True); time.sleep(1)
      GPIO.output(17, False); time.sleep(1)
  ```

## IoT Privacy, Security and Vulnerabilities
- **Vulnerabilities:** weak passwords, unpatched firmware, insecure defaults, plaintext protocols, physical access, long device lifetimes and a huge attack surface.
- **Security requirements:** confidentiality, integrity, availability, authentication, authorisation, non-repudiation and privacy.
- **Threat analysis:** identify assets, adversaries, attack vectors and impact; security tomography maps the layered attack surface, and the layered attacker model considers device, network, cloud and application layers.
- **Identity management:** unique device identities, certificates, key provisioning and rotation.
- **Access control:** least privilege, role-based policies, strong authentication such as mutual TLS.
- **Secure message communication:** TLS/DTLS, message authentication and end-to-end encryption.

## Smart City IoT Architecture
- **Street layer:** sensors, cameras, actuators and edge gateways (traffic, lighting, bins, air quality).
- **City layer:** local aggregation and short-latency services on district networks.
- **Data center layer:** cloud storage, analytics, digital twins and long-term data.
- **Services layer:** applications and APIs for citizens and departments - transport, utilities, safety, dashboards.
- Each layer communicates upward; security and management span all layers.

**Exam tip:** Draw the four-layer smart city diagram and name one example application per layer.

## Quick self-check
1. Which bus uses two wires and device addresses? - I2C (SDA and SCL).
2. Name three common IoT vulnerabilities. - Weak/default passwords, unpatched firmware and unencrypted communication.
3. What lives in the city layer of a smart city? - Local aggregation and low-latency services between street devices and the global data center.
