# WTCTT2026 Challenge Workspace

This repository contains practice challenge artifacts for WTCTT2026. It is organized by category, with each challenge distributed as a ZIP archive and any included solver or helper source kept alongside the archive.

## Repository layout

| Category | Contents |
| --- | --- |
| `Cryptography/` | Steganography and image-analysis artifacts, plus a Flask session/JWT-style challenge and its recovery helper. |
| `digital forensics/` | A Saleae logic-analyzer session and a macro-enabled forensic invoice document. |
| `miscellaneous/` | A text artifact for a miscellaneous challenge. |
| `network forensics/` | A packet capture containing mixed network traffic. |
| `programming/` | Robot command reconstruction, image generation, and a networked math-solving helper. |
| `rev/` | ELF binary reversing challenges and two containerized challenge sources. |

## Challenge inventory

### Cryptography

- `S_cat.zip` contains `cat.jpg`, a 1087x1447 progressive JPEG, and an accompanying macOS metadata file.
- `S_goonday_multiverse.zip` contains `goonday_multiverse.png`, a 1024x1536 PNG image.
- `JWT trust me bro/S_JWT_BRO_TRUST_ME.zip` contains:
  - `cookie.txt`: an admin Flask/JWT-style session cookie.
  - `readme.txt`: the Thai challenge instructions, asking for the signing secret and the two encoded flag parts.
- `JWT trust me bro/S_session_solver.zip` contains `session_solver.py`, a standard-library Python tool that decodes a Flask session cookie and brute-forces a secret from a plain or gzip-compressed wordlist. It can also forge an updated session when `--set` is supplied.

### Digital forensics

- `S_SilentWhisper.zip` contains `SilentWhisper.sal`, a Saleae Logic capture session. The session metadata identifies one digital channel at 9.6 MHz and includes `digital-0.bin` and trigger data.
- `S_WTCTT2026-forensic-invoice.zip` contains `invoice_Q4_2026.docm`, a macro-enabled Word document. The archive is password-protected; it cannot be inspected directly without its challenge password.

### Miscellaneous

- `S_message.zip` contains `message.txt`, a short UTF-8 text artifact.

### Network forensics

- `S_capture.zip` contains `capture.pcap`, a 38 MB packet capture with approximately 105,000 Ethernet frames. The capture includes SIP, DNS, MDNS, NTP, SSDP, RTP, TLS, HTTP, SSH, TCP, UDP, ICMP, and ARP traffic.

### Programming

- `Paint_Robot/S_commands.zip` contains `commands.txt`, a sequence of robot movement and pen commands. It also includes macOS metadata.
- `Paint_Robot/position_solve.py` simulates pen movement and ERASE operations from `solution/input.txt`, then reports the final position and painted coordinates. It prints a status message in Thai.
- `Paint_Robot/flag_solve.py` converts a list of solved coordinates into a 10x-scaled black-and-white `flag.png` using Pillow.
- `math insanity check/solve.py` connects to a TCP math challenge at `10.62.1.10:9481`, safely parses arithmetic expressions with Python ASTs, answers prompts, and handles the "Human/gender" prompt.

### Reverse engineering

- `S_555.zip` contains x86-64 and ARM64 Linux ELF binaries named `555` and `555-arm64`. Binary strings indicate guess-reading and encoded-flag functions.
- `d34d.zip` contains:
  - `chall`: an x86-64 ELF heap challenge.
  - `main.c`: a small allocation/edit/free/show menu with a fixed-address mapped flag page.
  - `flag.txt`: challenge flag data.
  - `ld-linux-x86-64.so.2` and `libc.so.6`: the challenge runtime libraries.
  - `Dockerfile` and `docker-compose.yml`: container deployment configuration for glibc 2.35.
- `flip.zip` contains:
  - `flip`: the launcher binary.
  - `stage2`: an ELF image loaded and remapped by `flip`.
  - `flip.c`: source that validates an ELF, maps its segments, accepts one memory offset and bit position, flips that bit, restores protections, and starts the image.
  - `flag.txt`: challenge flag data.
  - `Dockerfile` and `docker-compose.yml`: container deployment configuration.

## Helper dependencies

- The Python robot and math helpers require Python 3.
- `flag_solve.py` requires Pillow.
- `solve.py` in `programming/math insanity check/` requires the `pwntools` package.
- `capture.pcap` is readable with Wireshark or Tshark.
- The Saleae `.sal` file is a Zip-based Saleae Logic session and can be opened in Saleae Logic.
- Containerized reverse-engineering challenges can be built and started with Docker Compose.

## Notes

ZIP files are intentionally kept as challenge artifacts rather than pre-extracted in the repository. The helper scripts are included as solve aids and may assume that the relevant input files or services are available in the challenge environment.