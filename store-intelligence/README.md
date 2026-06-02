# Store Intelligence System

## Overview

Video analytics system for retail stores.

Features:

 Visitor counting
 Funnel analytics
 Billing queue analysis
 Conversion rate calculation
 Heatmaps
 Anomaly detection

## Architecture

Video
 YOLOv8
 ByteTrack
 Events
 FastAPI
 SQLite
 Dashboard APIs

## Setup

pip install -r requirements.txt

python -m uvicorn app.main:app --reload

## Docker

docker compose up --build

## API Endpoints

GET /health

POST /events/ingest

GET /stores/{id}/metrics

GET /stores/{id}/funnel

GET /stores/{id}/heatmap

GET /stores/{id}/anomalies