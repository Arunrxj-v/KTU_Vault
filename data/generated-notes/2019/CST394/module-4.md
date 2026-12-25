# Network Security (CST394) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers security for web traffic and remote login: the threats facing web applications, how SSL/TLS build a secure channel over TCP, how HTTPS uses it, and how SSH provides secure remote shells and tunnelling. The emphasis is on protocol layers and the services each protocol provides.

## Web security considerations and threats
The web is a client–server system with many intermediaries, so it has a broad attack surface.
- **Considerations:** the browser and web server are exposed to the Internet; state is limited (HTTP is stateless); users click links from untrusted sources.
- **Threats:** eavesdropping, message modification, spoofed sites, cross-site scripting, injection, session hijacking and malware downloads.
- Web security therefore needs confidentiality, authentication of the server (and optionally the client) and integrity.

## SSL architecture and protocols
SSL (Secure Sockets Layer) sits between the application layer and TCP and provides a secure channel.
- **Architecture:** SSL record protocol on top of TCP, and above it the handshake, change-cipher-spec, alert and application-data protocols.
- **Record protocol:** fragments data, compresses optionally, computes a MAC, encrypts and adds a header with content type and version.
- **Handshake protocol:** negotiates version and cipher suite, authenticates the server (and optionally the client) with certificates, and establishes shared session keys.
- SSL provides confidentiality, integrity and authentication.

## TLS and its differences from SSL
TLS (Transport Layer Security) is the successor to SSL (TLS 1.0 ≈ SSL 3.1).
- Uses a standardised HMAC-based MAC construction instead of SSL's ad-hoc MAC.
- The key derivation uses a pseudorandom function (PRF) over the master secret.
- Alert codes and certificate handling are cleaner, and the record format has explicit version fields.
- TLS has continued to evolve (1.2, 1.3), dropping weak ciphers and shortening the handshake in 1.3.
**Exam tip:** SSL and TLS are not interoperable versions; a question often asks for the protocol stack position (between application and TCP) and the services provided.

## HTTPS: connection initiation and closure
HTTPS is HTTP carried over SSL/TLS (default port 443).
- **Initiation:** TCP connection is established, then a TLS handshake runs (server certificate checked against trusted CAs), then HTTP requests are sent inside the encrypted channel.
- **Closure:** the TLS session is closed with close-notify alerts, then the TCP connection is terminated; abrupt closes can truncate data, so close-notify matters.
- HTTPS protects the whole HTTP exchange, including headers and cookies.

## SSH (Secure Shell)
SSH gives secure remote login and tunnelling over an untrusted network, with three protocols stacked on top of TCP.
- **Transport layer protocol:** server authentication and key exchange (Diffie–Hellman), encryption, MAC and compression; provides confidentiality and integrity.
- **User authentication protocol:** authenticates the user to the server using passwords, public keys or host-based methods.
- **Connection protocol:** multiplexes many logical channels (shell sessions, file transfer, port forwarding) over the single transport connection.
**Exam tip:** Know the order of the three SSH protocols: transport, then user authentication, then connection.

## Quick self-check
1. Where does SSL/TLS sit in the protocol stack? *Between the application layer and TCP.*
2. What is the main difference between SSL and TLS? *TLS is the standardised successor using HMAC, a PRF-based key derivation and cleaner alert/record formats.*
3. Which SSH protocol handles key exchange and encryption? *The transport layer protocol.*
