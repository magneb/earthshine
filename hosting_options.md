# Hosting Earthshine on GitHub Pages

## Overview

You want to publish the **Earthshine** dashboard to **GitHub Pages** while keeping the heavy data processing in your homelab. The goal is a "light and simple" hosted component.

**Key Constraints & Data:**
*   **Host:** GitHub Pages (Static Site Only).
*   **Data Volume:** ~50,000 datapoints (Timestamp, Absorbed Energy, Albedo).
*   **Data Size:** Estimated ~5 MB (Raw JSON), < 1 MB (Gzipped).
*   **Update Frequency:** Daily (or whenever the pipeline runs).

---

## Requirements for GitHub Pages

GitHub Pages only hosts **static files** (HTML, CSS, JS, JSON, Images). It cannot run your Python `FastAPI` backend.

To migrate, you must:

1.  **Decouple the Frontend**: Modify `index.html` to fetch data from a static JSON file (e.g., `data.json`) instead of the API endpoint `/api/energy`.
2.  **Generate Static Data**: Create a script in your pipeline that queries the database and dumps the result to `data.json`.
3.  **Automate Deployment**: Your homelab pipeline needs to push the updated `data.json` (and the web assets) to the GitHub repository.

### Required Changes

#### 1. Frontend (`index.html`)
Replace the API call in your JavaScript:

```javascript
// OLD
// const response = await fetch('/api/energy');

// NEW
const response = await fetch('data.json');
```

#### 2. Data Export Script (`export_data.py`)
A simple Python script to run in your homelab:

```python
import json
import asyncio
from app.db import Database

async def export():
    db = Database("postgresql://...")
    await db.connect()
    # Fetch only necessary columns to keep size down
    rows = await db.pool.fetch("SELECT timestamp, absorbed_energy, albedo FROM images ORDER BY timestamp ASC")
    
    data = [{
        "date": r['timestamp'].strftime("%Y-%m-%d %H:%M:%S"),
        "absorbed_energy": r['absorbed_energy'],
        "albedo": r['albedo']
    } for r in rows]
    
    with open('docs/data.json', 'w') as f:
        json.dump(data, f)
    
    await db.close()

if __name__ == "__main__":
    asyncio.run(export())
```

---

## Hosting Options for 50,000 Datapoints

Since your dataset is small (~5 MB), you have excellent "lightweight" options.

### Option 1: The "Git-Native" Approach (Recommended)
Host the data file (`data.json`) directly in the GitHub repository along with your HTML.

*   **How it works**: Your pipeline generates `data.json`, commits it to the `gh-pages` branch, and pushes to GitHub.
*   **Pros**:
    *   **Zero Cost**: Free hosting included with GitHub.
    *   **Simplest Architecture**: No external services, accounts, or CORS issues.
    *   **Versioning**: You have a history of your data snapshots in Git.
*   **Cons**:
    *   **Repo Growth**: The `.git` folder will grow by ~5MB every commit. Over 5 years (1800 days), that's ~9GB of history.
    *   **Mitigation**: Use a "deploy" branch that you force-push to (rewriting history) or use `git checkout --orphan` to keep the history small.
*   **Verdict**: **Best for starting out.** The size is trivial for now.

### Option 2: Cloudflare R2 / AWS S3 (Object Storage)
Host the static site on GitHub Pages, but fetch the data from a cheap Object Storage bucket.

*   **How it works**: Your pipeline uploads `data.json` to an S3-compatible bucket. The frontend fetches `https://your-bucket.com/data.json`.
*   **Pros**:
    *   **Clean Git History**: No data churn in your source code repo.
    *   **Scalable**: Can handle 50MB or 500MB easily if you add more columns later.
    *   **Cost**: Cloudflare R2 has a generous free tier (10GB storage, free egress). AWS S3 is very cheap for 5MB.
*   **Cons**:
    *   **Complexity**: Need to manage CORS headers and API keys/credentials in your pipeline.
*   **Verdict**: **Best if you want to keep your git repo pristine.**

### Option 3: Compressed/Split Static Files
Host in the repo (like Option 1), but optimize the storage format.

*   **How it works**: Instead of one big `data.json`, you save files by year (`data/2023.json`, `data/2024.json`) or use a compressed format like **Apache Parquet** or **MessagePack** (if using a JS library to decode).
*   **Pros**:
    *   **Performance**: Frontend only loads the data it needs (e.g., "Load 2024" first, then load history in background).
    *   **Git Friendly**: You only modify the current year's file, reducing diff noise.
*   **Cons**:
    *   **Frontend Complexity**: Logic needed to stitch multiple files together.
*   **Verdict**: **Overkill for 5MB.** Browsers can load 5MB in a blink. Only do this if the dataset grows to >20MB.

---

## Summary Recommendation

**Go with Option 1 (Git-Native).**

1.  **Size is fine**: 5MB is nothing for modern internet connections or GitHub repos.
2.  **Simple**: You already have `git` in your pipeline.
3.  **Update Mechanism**:
    *   Run pipeline -> Update DB.
    *   Run `export_data.py` -> Generate `docs/data.json`.
    *   `cd docs && git add . && git commit -m "Update data" && git push`
4.  **GitHub Pages Config**: Point GitHub Pages to serve from the `/docs` folder of your main branch.

### Updating the Data
To enable updates from your homelab:
1.  Create a dedicated SSH key for your homelab machine.
2.  Add the public key as a **Deploy Key** in your GitHub repository settings (with Write access).
3.  Add a step to your `pipeline.py` or `docker-compose` workflow to run the git commands after processing.
