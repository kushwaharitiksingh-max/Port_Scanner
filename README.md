# Python Port Scanner

A lightweight Python script built for authorized network reconnaissance and open-port discovery during Kali Linux lab testing.

## Overview

This project is part of my hands-on cybersecurity and networking portfolio as a 3rd-year BCA student at Teerthanker Mahaveer University. It connects to target TCP ports to identify which services are reachable, helping reinforce socket programming and pre-enumeration concepts alongside tools like Nmap, Wireshark, Netcat/Ncat, and Traceroute.

## Features

- Scans a target host across a specified port or port range
- Reports open TCP ports clearly for quick reconnaissance notes
- Uses Python standard networking libraries with minimal setup
- Designed for local lab testing and educational security practice

## Requirements

- Python 3.x
- Linux / Kali Linux terminal (or any OS with Python 3 installed)

## Usage

Replace `<script_name>.py` and flags below with the actual filename and CLI arguments in your repository:

```bash
python3 <script_name>.py -t <target-ip-or-lab-host> -p 1-1024
