# Medical Telegram Data Warehouse

An end-to-end data engineering project that builds a modern data platform from raw Telegram messages into an analytical warehouse and API. The pipeline extracts data from Ethiopian medical Telegram channels, transforms it using dbt, enriches it with YOLO object detection, and exposes insights through FastAPI, orchestrated with Dagster.

## Project Overview

Kara Solutions requires a scalable data product that generates actionable insights about Ethiopian medical businesses using public Telegram channels.
This project implements a modern ELT architecture:
**Telegram → Data Lake → PostgreSQL Warehouse → dbt → YOLO → FastAPI → Dagster**
The platform answers business questions such as:
- What are the most mentioned medical products?
- Which channels are most active?
- How does visual content affect engagement?
- What are daily and weekly posting trends?

## Tech Stack
- Python
- Telethon – Telegram scraping
- PostgreSQL (Supabase) – Data warehouse
- dbt – Transformations & modeling
- YOLOv8 (Ultralytics) – Image enrichment
- FastAPI – Analytical API
- Dagster – Pipeline orchestration

## Setup Instructions

- git clone https://github.com/Elshadayyyyy/medical-telegram-warehouse.git
- cd medical-telegram-warehouse
- python -m venv venv
- venv\Scripts\activate
- pip install -r requirements.txt
- Create a .env file: and add SUPABASE_DATABASE_URL, TELEGRAM_API_ID, TELEGRAM_API_HASH
- python src/scraper.py
- python src/loader.py
- cd medical_warehouse
- dbt debug
- dbt run
- dbt test
- python src/yolo_detect.py
- uvicorn api.main:app --reload

## Notes

- Ensure PostgreSQL (Supabase) credentials are correct for dbt transformations.
- YOLO requires ultralytics package and compatible GPU/CPU setup.
- Dagster multiprocess execution may create temporary directories for logs and IO.

