# RenewOpt — Renewable Energy Load Optimization Platform

## Overview

RenewOpt is a full-stack renewable energy optimization and smart-grid simulation platform designed to model and optimize the interaction between:

* Solar power generation
* Wind power generation
* Dynamic electricity demand
* Battery energy storage systems
* Flexible computational loads
* Electricity pricing systems
* Grid imports

The platform combines renewable energy simulation, operations research, backend engineering, data analytics, and infrastructure orchestration into one integrated deployable system.

---

# Core Objective

Renewable energy systems are highly intermittent.

Solar generation varies with daylight and weather.
Wind generation fluctuates stochastically.
Electricity demand changes dynamically throughout the day.

Modern renewable infrastructure increasingly uses:

* Battery storage
* Flexible compute workloads
* Optimization algorithms
* Dynamic pricing systems

RenewOpt was developed to simulate and optimize this ecosystem.

---

# Key Features

## Renewable Energy Simulation

### Solar Power Modeling

* Photovoltaic generation curves
* Daylight sinusoidal irradiance
* Capacity clipping
* Time-dependent production

### Wind Power Modeling

* Cubic wind-power relationship
* Stochastic wind generation
* Turbine operational constraints
* Capacity clipping

---

# Demand Modeling

Dynamic electricity demand simulation including:

* Morning ramp-up
* Industrial daytime loads
* Evening demand peaks
* Nighttime reduction
* Random stochastic variation

---

# Battery Energy Storage System (BESS)

Physics-based battery model including:

* State-of-charge tracking
* Charging efficiency
* Discharging efficiency
* Capacity constraints
* Charge/discharge rate limits

Battery SOC equation:

SOC(t+1) = SOC(t)

* η_charge × Charge
  − Discharge / η_discharge

---

# Flexible Compute Scheduling

Flexible compute loads represent controllable energy demand such as:

* AI model training
* Distributed compute clusters
* Bitcoin mining
* Datacenter workloads

The optimizer schedules compute dynamically based on:

* Renewable availability
* Electricity prices
* Battery state
* Grid conditions

---

# Optimization Engine

The optimization engine uses:

* Mixed Integer Linear Programming (MILP)
* PuLP optimization library
* CBC solver

## Optimization Objective

Maximize:

Compute Revenue − Grid Import Cost

---

# Energy Balance Constraint

The core physical constraint enforced:

Renewable

* Grid Imports
* Battery Discharge
  =
  Demand
* Compute Load
* Battery Charge

This ensures conservation of energy.

---

# Electricity Pricing Simulation

Dynamic electricity pricing model including:

* Base market price
* Demand-driven variation
* Stochastic volatility

---

# Dashboard Analytics

Interactive dashboard built using Streamlit and Plotly.

Visualizations include:

* Renewable generation curves
* Demand profiles
* Battery state-of-charge
* Electricity pricing
* Compute scheduling
* Grid imports
* Optimization telemetry

---

# Full System Architecture

```text
Dashboard (Streamlit)
        ↓
FastAPI Backend
        ↓
Simulation Engine
        ↓
MILP Optimization Engine
        ↓
PostgreSQL Persistence
        ↓
Interactive Visualization
```

---

# Technology Stack

## Backend

* Python
* FastAPI
* SQLAlchemy
* PuLP
* Pandas
* NumPy

## Frontend

* Streamlit
* Plotly

## Infrastructure

* Docker
* Docker Compose
* PostgreSQL

## Development Environment

* Fedora Linux KDE
* VS Code
* NVIDIA GTX 1650

---

# Project Structure

```text
renewopt/
│
├── backend/
│   ├── api/
│   ├── core/
│   ├── database/
│   ├── engine/
│   ├── models/
│   ├── optimizer/
│   ├── services/
│   └── simulator/
│
├── dashboard/
│   └── app.py
│
├── docker/
│   ├── backend.Dockerfile
│   └── dashboard.Dockerfile
│
├── tests/
├── report/
├── docker-compose.yml
├── requirements.txt
├── README.md
└── pyproject.toml
```

---

# Installation and Usage

## Clone Repository

```bash
git clone https://github.com/Laplaciann/renewable-load-optimization.git
cd renewable-load-optimization
```

---

# Run Using Docker

## Build and Start Services

```bash
docker compose up --build
```

This launches:

* FastAPI backend
* Streamlit dashboard
* PostgreSQL database

---

# Open Dashboard

Open browser:

```text
http://localhost:8501
```

---

# Stop Services

```bash
docker compose down
```

---

# Restart Existing Containers

```bash
docker compose up
```

---

# API Backend

Backend API runs at:

```text
http://localhost:8000
```

FastAPI automatically provides API docs at:

```text
http://localhost:8000/docs
```

---

# Database

PostgreSQL runs inside Docker.

Database credentials:

```text
POSTGRES_USER=renewopt
POSTGRES_PASSWORD=renewopt
POSTGRES_DB=renewopt_db
```

Port mapping:

```text
5433 → 5432
```

---

# Major Engineering Learnings

This project involved solving real-world engineering problems including:

* Python package resolution
* Docker networking
* Service discovery
* Inter-container communication
* PostgreSQL persistence
* Docker bind-mount conflicts
* Fedora SELinux permission handling
* Backend/frontend integration
* Optimization system debugging

---

# Mathematical Concepts Used

* Sinusoidal modeling
* Stochastic systems
* Battery physics
* Energy conservation
* Linear programming
* Mixed Integer Linear Programming
* Economic dispatch
* Time-series simulation
* Optimization theory

---

# Real-World Applications

RenewOpt is conceptually relevant to:

* Renewable energy companies
* Smart-grid systems
* AI datacenter optimization
* Bitcoin mining optimization
* Energy analytics firms
* Distributed compute infrastructure
* Grid balancing systems

---

# Future Improvements

Potential future extensions:

* Machine learning forecasting
* Reinforcement learning dispatch
* Live electricity market integration
* Cloud deployment
* Kubernetes orchestration
* Multi-region grid simulation
* Carbon intensity optimization
* Real-time telemetry ingestion

---

# Resume Highlights

This project demonstrates:

* Full-stack engineering
* Optimization systems
* Backend API development
* Renewable energy analytics
* Database engineering
* Container orchestration
* Infrastructure engineering
* Operations research
* Smart-grid modeling

---

# Author

Chirag Saxena

B.Tech Bioscience and Bioengineering

Interests:

* Renewable Energy Systems
* Optimization
* Data Science
* Computational Biology
* Infrastructure Engineering
* AI Systems

---

# License

This project is intended for educational, research, and portfolio purposes.
