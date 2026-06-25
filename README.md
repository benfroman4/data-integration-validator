
# Data Integration Validator

A lightweight Python tool for validating source-to-target data integrations.

## Overview

This tool compares two datasets (source vs target) and identifies:
- Missing records
- Field-level mismatches
- Data inconsistencies

It generates a structured Excel report that can be used for validation, reconciliation, and testing workflows.

---

## Features

- Configurable key column
- Selectable columns to compare
- Input validation (prevents invalid runs)
- Excel report output with:
  - Summary
  - Mismatches
  - Missing records
- Command-line interface (CLI)

---

## Example Usage


Project Structure
data-validator/
├── data/
├── output/
├── src/
│   └── validator.py
├── main.py
└── README.md

Tech Stack
Python
Pandas
OpenPyXL