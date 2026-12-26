# 📁 File Duplicate Finder & Storage Intelligence

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Streamlit](https://img.shields.io/badge/Framework-Streamlit-red)
![Analysis](https://img.shields.io/badge/Analysis-SHA256-orange)
![Status](https://img.shields.io/badge/Project-Completed-success)

## Overview

File Duplicate Finder & Storage Intelligence is a
Python-based file analysis dashboard.

It identifies exact duplicate files using SHA-256
hashing, analyzes file categories, extracts image
metadata and estimates potential storage savings.

## Problem Statement

Duplicate files consume unnecessary storage and make
file organization difficult.

This application helps users identify identical files
and understand how their uploaded files use storage.

## Objectives

- Analyze multiple uploaded files.
- Detect exact duplicate files.
- Group files using SHA-256 hashes.
- Analyze file categories and sizes.
- Extract image dimensions and formats.
- Estimate potential storage savings.
- Export analysis reports.

## Features

- Multiple file uploads.
- SHA-256 duplicate detection.
- Duplicate group identification.
- File category classification.
- Storage usage analysis.
- Largest file identification.
- Image metadata extraction.
- Interactive charts.
- CSV report export.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| Streamlit | Dashboard |
| Pandas | Data processing |
| Plotly | Visualization |
| hashlib | SHA-256 hashing |
| Pillow | Image metadata |

## Methodology

### Duplicate Detection

Every uploaded file is processed using SHA-256.

Files with identical hashes are classified as exact
duplicates.

### Storage Analysis

The application calculates total file sizes and
groups storage consumption by file category.

### Storage Savings

Potential savings are calculated by retaining one
copy from each group of identical files and counting
the remaining copies as removable.

### Image Metadata

Pillow extracts image width, height and format
from supported image files.

## Project Structure

file-storage-intelligence/
├── app.py
├── file_analyzer.py
├── requirements.txt
├── README.md
└── .gitignore

## Installation

Clone the repository:

    git clone https://github.com/ayushman-ece/file-storage-intelligence.git

Navigate into the project:

    cd file-storage-intelligence

Create a virtual environment:

    python -m venv .venv

Activate it:

    .venv\Scripts\activate

Install dependencies:

    pip install -r requirements.txt

Run the application:

    streamlit run app.py

## Limitations

- Files must be uploaded manually.
- Only exact duplicates are detected.
- Visually similar images are not detected.
- Analysis is limited to uploaded files.
- No files are automatically deleted.
- Storage savings are estimates.

## Future Improvements

- Local folder scanning.
- Perceptual image hashing.
- Similar image detection.
- Video duplicate detection.
- File organization recommendations.
- Secure duplicate removal with confirmation.
- PDF metadata extraction.

## Author

Ayushman Tiwari

GitHub:
https://github.com/ayushman-ece