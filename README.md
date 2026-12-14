# FuzzForge

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?logo=flask)
![Version](https://img.shields.io/badge/Version-0.2-blue)
![Status](https://img.shields.io/badge/Status-In%20Development-orange)
![License](https://img.shields.io/badge/License-MIT-green)

## Overview

FuzzForge is a modular API fuzzing and security testing framework built from scratch using Python. It identifies potential input validation flaws, unhandled server exceptions and unexpected API behaviour through automated testing.

## Current Features

- Dynamic boundary payload generation
- Data type mutation testing
- Automated HTTP requests
- Rule-based anomaly detection
- Input validation flaw detection
- Server error detection
- Request exception handling
- Scan statistics and execution timing
- Controlled local API testing environment

## Architecture

```mermaid
flowchart TD
    A[Payload Generator] --> B[Fuzzing Engine]
    B --> C[Target API]
    C --> D[HTTP Response]
    D --> E[Response Analyzer]
    E --> F[Scan Summary]
```

## Project Structure

```text
FuzzForge/
├── server.py
├── test_api.py
├── fuzzer.py
├── payload_generator.py
├── response_analyzer.py
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

## Installation

```bash
git clone https://github.com/Vknidhi/FuzzForge.git
cd FuzzForge
pip install -r requirements.txt
```

## Usage

Start the local test API:

```bash
python server.py
```

Open another terminal and execute:

```bash
python fuzzer.py
```

## Experimental Results

The following results were recorded against the deliberately flawed local registration API.

| Metric | Result |
|---|---:|
| Requests attempted | 12 |
| Normal responses | 6 |
| Server errors | 4 |
| Validation flaws | 2 |
| Request errors | 0 |
| Untested payloads | 0 |
| Execution time | 0.26 seconds |

These findings represent flagged test cases, not necessarily distinct security vulnerabilities. Execution time varies by environment.

## Development Roadmap

- [x] Local API testing environment
- [x] Basic fuzzing engine
- [x] Dynamic boundary payload generation
- [x] Type mutation testing
- [x] Rule-based anomaly detection
- [x] Exception handling
- [x] Scan statistics
- [ ] Configurable target endpoints
- [ ] Structured result objects
- [ ] JSON and HTML reporting
- [ ] OpenAPI integration
- [ ] Automated testing
- [ ] Detection accuracy evaluation
- [ ] CI/CD integration

## Disclaimer

FuzzForge is intended for educational purposes and authorized security testing only.

## License

MIT License.
