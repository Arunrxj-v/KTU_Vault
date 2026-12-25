# Systems & Network Security (CCT305) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

This module covers application-layer protocols - DNS, HTTP and SSL/TLS - and the security of web applications, including common hacking techniques and the countermeasures a sensitive-data application must implement.

## DNS

**Past KTU question:** Define the Domain Name System (DNS) and discuss its significance.

- DNS is a hierarchical, distributed naming system that maps names to addresses (A/AAAA), mail servers (MX), aliases (CNAME), and other records.
- Clients query recursive resolvers, which walk the root → TLD → authoritative hierarchy and cache results.
- Significance: it makes the Internet usable by humans and underpins email, web, and service discovery.
- Security: DNS has no inherent authentication; mitigations include DNSSEC, filtering resolvers, and monitoring for cache poisoning and tunnelling.

## HTTP

**Past KTU question:** Explain the working of HTTP with a neat diagram.

- HTTP is a stateless request-response protocol: the client sends a method (GET, POST, PUT, DELETE) with headers, and the server returns a status code (200, 301, 404, 500) with headers and a body.
- Request → server → response; cookies and sessions add state.
- Diagram: browser --GET /page HTTP/1.1--> server; server --HTTP/1.1 200 OK + content--> browser.
- HTTPS wraps HTTP in TLS for confidentiality and integrity; HSTS prevents downgrade.

## SSL Alert Protocol

**Past KTU question:** What is the purpose of SSL(Secure Socket Layer) Alert Protocol?

- The alert protocol carries warnings and fatal errors between peers in the SSL/TLS record layer.
- Alerts notify of problems such as handshake failure, bad certificate, decryption error, or unexpected message.
- `close_notify` signals an orderly shutdown, preventing truncation attacks.
- Fatal alerts terminate the session immediately; warning alerts may allow it to continue.

## Web hacking techniques

**Past KTU question:** Discuss various techniques of web hacking.

- SQL injection: malicious input alters a database query.
- Cross-site scripting (XSS): attacker scripts execute in a victim's browser.
- CSRF: a victim's session is used to submit unintended requests.
- Directory traversal and insecure file upload/inclusion.
- Session hijacking and broken authentication.
- Command injection and server misconfiguration.

**Exam tip:** Be able to sketch an example of SQL injection such as `' OR '1'='1` and its prepared-statement fix.

## Securing web applications with sensitive data

**Past KTU question:** What are the key security measures that a Web-based application dealing with sensitive data must address?

- Validate all input on the server and encode output.
- Use strong authentication and secure session management (HttpOnly, Secure, SameSite cookies).
- Enforce HTTPS everywhere and encrypt sensitive data at rest.
- Apply least privilege to databases and services.
- Log, monitor, and rate-limit; use a WAF as defence in depth.
- Keep dependencies patched and test regularly (SAST, DAST, penetration tests).

## Quick self-check

1. What does DNSSEC add? Cryptographic authentication of DNS records.
2. Which header forces HTTPS? Strict-Transport-Security (HSTS).
3. Name the alert that ends a TLS session cleanly. close_notify.
