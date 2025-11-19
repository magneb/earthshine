# EPIC H5 Sample Analysis

## File Overview
*   **File**: `epic_1b_20250715134039_03.h5`
*   **Date**: 2025-07-15 13:40:39 UTC
*   **Bands Present**: 443nm (Blue), 551nm (Green), 680nm (Red), 688nm, 764nm.
*   **Missing Bands**: UV (317, 325, 340, 388) and NIR (780).

## Key Metadata
*   **Units**: `counts/second` (Requires calibration).
*   **Geolocation**: Pixel-level data available, including `SunAngleZenith` (critical for incident energy).
*   **Exposure**: Varies per band (e.g., 22ms for 551nm, 101ms for 764nm).

## Calibration Strategy
The file uses `EPIC_CalFile_v14.txt` but does not embed coefficients. Based on research (Version 2/3), we will use the following **Gain Coefficients ($K_\lambda$)** to convert `counts/sec` to **Reflectance (Albedo)**:

| Band | Wavelength | Coefficient ($K_\lambda$) | Note |
| :--- | :--- | :--- | :--- |
| Blue | 443nm | **0.835** | |
| Green | 551nm | **0.666** | **Selected for Initial Estimate** |
| Red | 680nm | **0.934** | |

$$ \text{Albedo} \approx \text{Counts/Sec} \times K_\lambda $$

## Proposed Physics Model (Single Band)
To start, we will estimate the Earth's energy budget using the **Green Band (551nm)** as a proxy for visible albedo.

1.  **Read Data**:
    *   Image: `Band551nm/Image` ($C$)
    *   Zenith: `Band551nm/Geolocation/Earth/SunAngleZenith` ($Z$)
2.  **Calculate Albedo**:
    *   $\alpha = C \times 0.666$
3.  **Calculate Incident Energy**:
    *   $E_{in} = 1361 \times \cos(Z)$ (W/m²)
4.  **Calculate Absorbed Energy**:
    *   $E_{abs} = E_{in} \times (1 - \alpha)$
5.  **Integrate**:
    *   Sum $E_{abs}$ over all illuminated pixels and multiply by pixel area (~25x25km at nadir, corrected for projection).

## Next Steps
1.  Implement `physics.py` using this model.
2.  Update Pipeline to fetch H5 files.
