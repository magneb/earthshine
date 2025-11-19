# Earthshine 🌍

**Earthshine** is a data pipeline and visualization platform designed to estimate Earth's absorbed solar energy using satellite imagery from NASA's DSCOVR EPIC mission.

## 🚀 Project Overview

The goal of Earthshine is to provide a near-real-time estimate of Earth's energy budget by analyzing the albedo (reflectivity) of the sunlit Earth disk.

*   **Data Source**: NASA DSCOVR EPIC Level 1B (H5) files from the Atmospheric Science Data Center (ASDC).
*   **Core Metric**: Absorbed Energy (Petawatts).
*   **Methodology**: Single-band radiometric calibration (Green channel) combined with precise geometric modeling of solar interception.

## 🛠️ Architecture

The project follows a "Small Lovable Product" philosophy, prioritizing simplicity and robustness.

### 1. Data Pipeline (`app/pipeline/`)
*   **Client**: Authenticated async client for NASA's EarthData API.
*   **Physics Engine** (`app/pipeline/physics/`):
    *   **Calibration**: Converts raw counts/second to Albedo using an empirically tuned K-factor ($1.0 \times 10^{-5}$).
    *   **Geometry**: Calculates precise Earth-Sun distance and Intercepted Solar Power ($P_{int} \approx 168$ PW).
    *   **Integration**: Computes total absorbed energy by integrating albedo over the illuminated disk.
*   **Orchestrator**: `pipeline.py` manages the flow: Fetch Metadata -> Download H5 -> Process Physics -> Save to DB.

### 2. Database (`app/db.py`)
*   **PostgreSQL**: Stores image metadata, calculated energy, and albedo values.
*   **Schema**: `images` table with JSONB support for orbital data.

### 3. Web Dashboard (`app/web/`)
*   **Backend**: FastAPI serving HTML and JSON API.
*   **Frontend**: Jinja2 templates + HTMX for interactivity.
*   **Visualization**: Chart.js time-series graph displaying Absorbed Energy (PW).

## 🧪 Physics Model

Current implementation uses a simplified single-band proxy:

1.  **Band Selection**: Green Band (551nm) is used as a proxy for broadband visible albedo.
2.  **Calibration**:
    $$ \text{Albedo} = \text{Counts/sec} \times K $$
    Where $K = 1.0 \times 10^{-5}$.
3.  **Intercepted Power**:
    $$ P_{int} = S_0 \times \left(\frac{1}{d_{AU}}\right)^2 \times \pi R_{Earth}^2 $$
4.  **Absorbed Energy**:
    $$ E_{abs} = P_{int} \times (1 - \bar{\alpha}) $$

## ⚡ Quick Start

### Prerequisites
*   Docker & Docker Compose
*   NASA EarthData Token (for H5 downloads)

### Setup
1.  **Clone the repo**:
    ```bash
    git clone <repo_url>
    cd earthshine
    ```

2.  **Configure Environment**:
    Create a `.env` file:
    ```ini
    NASA_EARTHDATA_TOKEN=your_token_here
    POSTGRES_PASSWORD=password
    ```

3.  **Run with Docker**:
    ```bash
    docker compose up -d --build
    ```

4.  **Trigger Ingest Pipeline**:
    ```bash
    docker compose exec app python pipeline.py
    ```

5.  **View Dashboard**:
    Visit [http://localhost:8000](http://localhost:8000).

## 📂 Repository Structure

```
earthshine/
├── app/
│   ├── db.py                 # Database interface
│   ├── pipeline/
│   │   ├── client.py         # NASA API Client
│   │   └── physics/          # Physics Engine Package
│   │       ├── calibration.py
│   │       ├── geometry.py
│   │       └── core.py
│   └── web/                  # Web Application
│       ├── main.py
│       └── templates/
├── data/                     # Local data storage (gitignored)
├── pipeline.py               # Pipeline entrypoint
├── docker-compose.yml        # Container orchestration
└── pyproject.toml            # Python dependencies
```

## 📝 Design Decisions
*   **Python-First**: Core logic in Python for ecosystem support (`numpy`, `h5py`, `fastapi`).
*   **Thick Database**: Logic pushed to DB where appropriate (JSONB, aggregation).
*   **Test-Alongside**: Verification scripts run against the live environment.
