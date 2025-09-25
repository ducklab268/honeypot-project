# Cowrie Honeypot Project

## About
This project is based on the [Cowrie Honeypot](https://github.com/cowrie/cowrie).  
It is a medium-interaction SSH and Telnet honeypot designed to log brute force attacks, shell interaction, and malware downloads.

This repository contains:
- Example Cowrie configuration
- A simple Python parser to follow and display Cowrie JSON logs
- Small example log for demonstration

## Features
- SSH honeypot (default port 2222)
- Captures failed login attempts and session metadata
- Stores logs in `var/log/cowrie/` (text + JSON)
- Lightweight parser to show failed/successful logins in human-readable format

## Quick start (assumes you have Cowrie installed separately)
1. Activate your Cowrie venv:
   ```bash
   source ~/cowrie/cowrie-env/bin/activate
