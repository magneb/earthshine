# Earthshine 🌍✨

> **Estimating Earth's absorbed energy from the L1 Lagrange point.**

Earthshine is a data pipeline and visualization platform that ingests satellite imagery from NASA's DSCOVR EPIC mission to calculate the Earth's energy budget. By analyzing spectral data from the L1 Lagrange point, we aim to provide a near real-time estimate of absorbed solar energy.

## 🚀 Features

*   **Automated Ingest**: Fetches daily imagery from the NASA DSCOVR EPIC API.
*   **Throttled Client**: Respects API rate limits to ensure reliable data collection.
*   **Data Warehouse**: Stores image metadata and orbital telemetry in PostgreSQL.
*   **Physics Engine**: *[In Progress]* Calculates per-pixel albedo and absorbed energy.
*   **Visualization**: *[Planned]* Interactive time-series dashboard.

## 🛠️ Tech Stack

*   **Backend**: Python 3.12, FastAPI (Planned)
*   **Database**: PostgreSQL 16
*   **Infrastructure**: Docker Compose (Dev), Kubernetes (Prod)
*   **Dependency Management**: `uv`

## ⚡ Quick Start

### Prerequisites

*   Docker & Docker Compose
*   (Optional) NASA API Key (if using `api.nasa.gov` mirror)

### Running Locally

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/yourusername/earthshine.git
    cd earthshine
    ```

2.  **Configure Environment:**
    ```bash
    cp .env.example .env
    # Edit .env if needed
    ```

3.  **Start the Stack:**
    ```bash
    docker compose up -d --build
    ```

4.  **Run the Pipeline (Manual Trigger):**
    ```bash
    docker compose exec app python pipeline.py
    ```

## 🗺️ Roadmap

- [x] Project Scaffolding & Docker Setup
- [x] NASA API Client with Throttling
- [x] Database Schema & Metadata Storage
- [ ] Image Processing & Physics Calculations
- [ ] Web Dashboard & Visualization

## 🤝 Contributing

This project follows a "Small Lovable Product" philosophy. We prioritize quality and test-verified features. Please see `AGENTS.md` for our coding guidelines.

## 📄 License

MIT
