# DSCOVR EPIC Level 1B Version 3

## Overview
*   **Impact**: The current code underestimates albedo by a factor of ~66,000. This is a critical bug.
*   **Correction**: Update `K_FACTOR_551NM` to `0.666`.

### 3. PDF Documentation
*   Attempted to read `DSCOVR_EPIC_Data_Format_Control_Book_V03.pdf` via Docker.
# DSCOVR EPIC Level 1B Version 3

## Overview
*   **Impact**: The current code underestimates albedo by a factor of ~66,000. This is a critical bug.
*   **Correction**: Update `K_FACTOR_551NM` to `0.666`.

### 3. PDF Documentation
*   Attempted to read `DSCOVR_EPIC_Data_Format_Control_Book_V03.pdf` via Docker.
*   Confirmed the presence of metadata attributes and the binary nature of the mask.

### 4. Solar Ephemeris
*   **Observation**: The H5 file contains `solar_ephemeris_x_position`, `y`, `z` in kilometers (J2000 coordinates).
*   **Relevance**: We are currently using an approximate formula for Earth-Sun distance in `geometry.py`.
*   **Recommendation**: Future improvements should use these exact ephemeris values to calculate `distance_au` for higher precision.
# DSCOVR EPIC Level 1B Version 3

## Overview
*   **Impact**: The current code underestimates albedo by a factor of ~66,000. This is a critical bug.
*   **Correction**: Update `K_FACTOR_551NM` to `0.666`.

### 3. PDF Documentation
*   Attempted to read `DSCOVR_EPIC_Data_Format_Control_Book_V03.pdf` via Docker.
# DSCOVR EPIC Level 1B Version 3

## Overview
*   **Impact**: The current code underestimates albedo by a factor of ~66,000. This is a critical bug.
*   **Correction**: Update `K_FACTOR_551NM` to `0.666`.

### 3. PDF Documentation
*   Attempted to read `DSCOVR_EPIC_Data_Format_Control_Book_V03.pdf` via Docker.
*   Confirmed the presence of metadata attributes and the binary nature of the mask.

### 4. Solar Ephemeris
*   **Observation**: The H5 file contains `solar_ephemeris_x_position`, `y`, `z` in kilometers (J2000 coordinates).
*   **Relevance**: We are currently using an approximate formula for Earth-Sun distance in `geometry.py`.
*   **Recommendation**: Future improvements should use these exact ephemeris values to calculate `distance_au` for higher precision.
    *   $d_{km} = \sqrt{x^2 + y^2 + z^2}$
    *   $d_{AU} = d_{km} / 149597870.7$

# DSCOVR EPIC Level 1B Version 3

## Overview
*   **Impact**: The current code underestimates albedo by a factor of ~66,000. This is a critical bug.
*   **Correction**: Update `K_FACTOR_551NM` to `0.666`.

### 3. PDF Documentation
*   Attempted to read `DSCOVR_EPIC_Data_Format_Control_Book_V03.pdf` via Docker.
# DSCOVR EPIC Level 1B Version 3

## Overview
*   **Impact**: The current code underestimates albedo by a factor of ~66,000. This is a critical bug.
*   **Correction**: Update `K_FACTOR_551NM` to `0.666`.

### 3. PDF Documentation
*   Attempted to read `DSCOVR_EPIC_Data_Format_Control_Book_V03.pdf` via Docker.
*   Confirmed the presence of metadata attributes and the binary nature of the mask.

### 4. Solar Ephemeris
*   **Observation**: The H5 file contains `solar_ephemeris_x_position`, `y`, `z` in kilometers (J2000 coordinates).
*   **Relevance**: We are currently using an approximate formula for Earth-Sun distance in `geometry.py`.
*   **Recommendation**: Future improvements should use these exact ephemeris values to calculate `distance_au` for higher precision.
# DSCOVR EPIC Level 1B Version 3

## Overview
*   **Impact**: The current code underestimates albedo by a factor of ~66,000. This is a critical bug.
*   **Correction**: Update `K_FACTOR_551NM` to `0.666`.

### 3. PDF Documentation
*   Attempted to read `DSCOVR_EPIC_Data_Format_Control_Book_V03.pdf` via Docker.
# DSCOVR EPIC Level 1B Version 3

## Overview
*   **Impact**: The current code underestimates albedo by a factor of ~66,000. This is a critical bug.
*   **Correction**: Update `K_FACTOR_551NM` to `0.666`.

### 3. PDF Documentation
*   Attempted to read `DSCOVR_EPIC_Data_Format_Control_Book_V03.pdf` via Docker.
*   Confirmed the presence of metadata attributes and the binary nature of the mask.

### 4. Solar Ephemeris
*   **Observation**: The H5 file contains `solar_ephemeris_x_position`, `y`, `z` in kilometers (J2000 coordinates).
*   **Relevance**: We are currently using an approximate formula for Earth-Sun distance in `geometry.py`.
*   **Recommendation**: Future improvements should use these exact ephemeris values to calculate `distance_au` for higher precision.
    *   $d_{km} = \sqrt{x^2 + y^2 + z^2}$
    *   $d_{AU} = d_{km} / 149597870.7$

### 5. Lunar Presence & Quality Flags
*   **Lunar FOV**: `field_of_view_lunar` (0 or 1). Indicates if the Moon is in the field of view.
    *   **Relevance**: Lunar transits can affect the energy budget (shadow or occlusion). We should log this flag.
*   **Bad Pixels**: `percent_bad_pixels`.
# DSCOVR EPIC Level 1B Version 3

## Overview
*   **Impact**: The current code underestimates albedo by a factor of ~66,000. This is a critical bug.
*   **Correction**: Update `K_FACTOR_551NM` to `0.666`.

### 3. PDF Documentation
*   Attempted to read `DSCOVR_EPIC_Data_Format_Control_Book_V03.pdf` via Docker.
# DSCOVR EPIC Level 1B Version 3

## Overview
*   **Impact**: The current code underestimates albedo by a factor of ~66,000. This is a critical bug.
*   **Correction**: Update `K_FACTOR_551NM` to `0.666`.

### 3. PDF Documentation
*   Attempted to read `DSCOVR_EPIC_Data_Format_Control_Book_V03.pdf` via Docker.
*   Confirmed the presence of metadata attributes and the binary nature of the mask.

### 4. Solar Ephemeris
*   **Observation**: The H5 file contains `solar_ephemeris_x_position`, `y`, `z` in kilometers (J2000 coordinates).
*   **Relevance**: We are currently using an approximate formula for Earth-Sun distance in `geometry.py`.
*   **Recommendation**: Future improvements should use these exact ephemeris values to calculate `distance_au` for higher precision.
# DSCOVR EPIC Level 1B Version 3

## Overview
*   **Impact**: The current code underestimates albedo by a factor of ~66,000. This is a critical bug.
*   **Correction**: Update `K_FACTOR_551NM` to `0.666`.

### 3. PDF Documentation
*   Attempted to read `DSCOVR_EPIC_Data_Format_Control_Book_V03.pdf` via Docker.
# DSCOVR EPIC Level 1B Version 3

## Overview
*   **Impact**: The current code underestimates albedo by a factor of ~66,000. This is a critical bug.
*   **Correction**: Update `K_FACTOR_551NM` to `0.666`.

### 3. PDF Documentation
*   Attempted to read `DSCOVR_EPIC_Data_Format_Control_Book_V03.pdf` via Docker.
*   Confirmed the presence of metadata attributes and the binary nature of the mask.

### 4. Solar Ephemeris
*   **Observation**: The H5 file contains `solar_ephemeris_x_position`, `y`, `z` in kilometers (J2000 coordinates).
*   **Relevance**: We are currently using an approximate formula for Earth-Sun distance in `geometry.py`.
*   **Recommendation**: Future improvements should use these exact ephemeris values to calculate `distance_au` for higher precision.
    *   $d_{km} = \sqrt{x^2 + y^2 + z^2}$
    *   $d_{AU} = d_{km} / 149597870.7$

# DSCOVR EPIC Level 1B Version 3

## Overview
*   **Impact**: The current code underestimates albedo by a factor of ~66,000. This is a critical bug.
*   **Correction**: Update `K_FACTOR_551NM` to `0.666`.

### 3. PDF Documentation
*   Attempted to read `DSCOVR_EPIC_Data_Format_Control_Book_V03.pdf` via Docker.
# DSCOVR EPIC Level 1B Version 3

## Overview
*   **Impact**: The current code underestimates albedo by a factor of ~66,000. This is a critical bug.
*   **Correction**: Update `K_FACTOR_551NM` to `0.666`.

### 3. PDF Documentation
*   Attempted to read `DSCOVR_EPIC_Data_Format_Control_Book_V03.pdf` via Docker.
*   Confirmed the presence of metadata attributes and the binary nature of the mask.

### 4. Solar Ephemeris
*   **Observation**: The H5 file contains `solar_ephemeris_x_position`, `y`, `z` in kilometers (J2000 coordinates).
*   **Relevance**: We are currently using an approximate formula for Earth-Sun distance in `geometry.py`.
*   **Recommendation**: Future improvements should use these exact ephemeris values to calculate `distance_au` for higher precision.
    *   $d_{km} = \sqrt{x^2 + y^2 + z^2}$
    *   $d_{AU} = d_{km} / 149597870.7$

### 5. Lunar Presence & Quality Flags
*   **Lunar FOV**: `field_of_view_lunar` (0 or 1). Indicates if the Moon is in the field of view.
    *   **Relevance**: Lunar transits can affect the energy budget (shadow or occlusion). We should log this flag.
*   **Bad Pixels**: `percent_bad_pixels`.
    *   **Relevance**: High values indicate degraded data quality. We should consider a threshold for discarding images.

### 6. Missing Physics Data
*   **Solar Spectral Irradiance ($E_{0,\lambda}$)**: Found in `data/misc/e490_00a_amo.xls`.
    *   **Columns**: `Wavelength, microns` and `E-490 W/m2/micron`.
    *   **Usage**: We can interpolate this data to find $E_{0,\lambda}$ for each EPIC band center.
*   **Bandwidth (FWHM)**: Found via web search (NASA/eoPortal).
    *   **317.5 nm**: 1.0 nm
    *   **325 nm**: 2.0 nm
    *   **340 nm**: 3.0 nm
    *   **388 nm**: 3.0 nm
    *   **443 nm**: 3.0 nm
    *   **551 nm**: 3.0 nm
    *   **680 nm**: 3.0 nm
    *   **687.75 nm**: 0.8 nm
    *   **764 nm**: 1.0 nm
    *   **779.5 nm**: 2.0 nm
    *   **Formula**: $E_{band} \approx E_{0,\lambda} \times \text{FWHM} \times \text{Albedo}$.