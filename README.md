# FuzzForge

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?logo=flask)
![Version](https://img.shields.io/badge/Version-0.1-blue)
![Status](https://img.shields.io/badge/Status-In%20Development-orange)

## Overview

FuzzForge is a custom API fuzzing framework designed to identify potential input validation flaws and unexpected server behaviour through automated security testing.

Built from scratch using Python, this project explores API security, fuzzing methodologies and automated vulnerability assessment.

## Current Features

- Automated HTTP POST requests
- Multiple input payload testing
- HTTP status code analysis
- Server error detection
- Controlled local API testing environment

## Architecture

```mermaid
flowchart TD
    A[Payload List] --> B[Fuzzing Engine]
    B --> C[Target API]
    C --> D[HTTP Response]
    D --> E[Response Analyzer]
    E --> F[Test Results]
```

## Installation

```bash
pip install -r requirements.txt
```

## Usage

Start the local test API:

```bash
python server.py
```

Open another terminal and run:

```bash
python fuzzer.py
```

## Development Roadmap

- [x] Local API testing environment
- [x] Basic fuzzing engine
- [x] HTTP response analysis
- [ ] Dynamic payload generation
- [ ] Advanced anomaly detection
- [ ] Exception handling
- [ ] OpenAPI integration
- [ ] Security report generation
- [ ] Automated testing
- [ ] CI/CD integration

## Disclaimer

This project is intended for educational purposes and authorized security testing only.
