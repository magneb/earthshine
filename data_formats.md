# Alternative Data Formats for Earthshine

You asked if there are better formats than a custom JSON. For 50,000 datapoints (~5MB JSON), you have several excellent options that can reduce size and improve parsing speed.

## 1. CSV (Comma Separated Values) - *The Practical Choice*
A simple text file where values are separated by commas.

*   **Size**: ~40-50% smaller than JSON (no repeated keys like `"absorbed_energy":` for every row).
*   **Browser Support**: Native text fetching. Requires a tiny parser (like `PapaParse` or a 5-line custom function).
*   **Pros**:
    *   **Human Readable**: easy to debug.
    *   **Universal**: Opens in Excel, Python (`pandas.read_csv`), R, etc.
    *   **Streaming**: Can be read line-by-line if it gets huge.
*   **Cons**: No nested data (flat structure only), but your data is flat anyway.
*   **Verdict**: **Highly Recommended.** It cuts your file size in half with almost zero added complexity.

## 2. Apache Arrow / Feather - *The Performance Choice*
A binary format designed for high-performance analytics. It maps directly to memory.

*   **Size**: Similar to CSV (binary packed), but compresses extremely well (with LZ4/Zstd).
*   **Browser Support**: Requires `apache-arrow` JS library (~100kb).
*   **Pros**:
    *   **Zero-Copy**: Data is loaded from network directly into memory without CPU-heavy JSON parsing.
    *   **Typed**: Preserves data types (float32, timestamp) perfectly.
    *   **Python Native**: `df.to_feather('data.arrow')` is instant.
*   **Cons**: Binary format (can't open in Notepad).
*   **Verdict**: **Best for "Professional" Data Distribution.** If users want to do analysis in Python/Pandas, they love Arrow files.

## 3. Apache Parquet - *The Archival Choice*
The gold standard for big data storage. Columnar and heavily compressed.

*   **Size**: Smallest (highly compressed). Likely < 1MB for your dataset.
*   **Browser Support**: Requires `parquet-wasm` or similar (heavy, ~1MB+ WASM blob).
*   **Pros**:
    *   **Efficient**: Great for querying specific columns without reading the whole file.
    *   **Standard**: The standard for data lakes.
*   **Cons**: **Overkill for the web.** Decoding Parquet in the browser is CPU/Memory intensive compared to just reading a CSV.
*   **Verdict**: Great for *downloading* (distribution), bad for *live visualization* on a simple page.

## 4. SQLite (WASM) - *The Query Choice*
Host a `.sqlite` database file and query it in the browser.

*   **Size**: Slightly larger than binary formats due to indexes.
*   **Browser Support**: `sql.js` or `sqlite-wasm`.
*   **Pros**:
    *   **SQL**: You can run `SELECT avg(albedo) FROM data WHERE date > '2023-01-01'` directly in the client.
*   **Cons**: Heavy setup.
*   **Verdict**: Only if you need complex filtering/aggregation on the client side.

---

## Recommendation

### For the Web Visualization: **CSV**
It's the "sweet spot."
*   **Size**: ~2-3 MB (vs 5MB JSON).
*   **Speed**: Faster to download.
*   **Simplicity**: Trivial to generate in Python and parse in JS.

### For Distribution (Downloads): **Parquet or Arrow**
If you want to let other scientists/users download the data, offer a `.parquet` link. It's much smaller and preserves metadata better than CSV.

### Implementation Example (CSV)

**Python (Export):**
```python
import pandas as pd
# ... fetch data ...
df = pd.DataFrame(data)
df.to_csv('docs/data.csv', index=False, float_format='%.4f') # Rounding saves bytes!
```

**JavaScript (Frontend):**
```javascript
const response = await fetch('data.csv');
const text = await response.text();
// Simple parser: split by newline, then by comma
const rows = text.split('\n').slice(1).map(row => {
    const [date, energy, albedo] = row.split(',');
    return { date, energy: parseFloat(energy), albedo: parseFloat(albedo) };
});
```
