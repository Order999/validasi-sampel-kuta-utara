"""
Konfigurasi Standalone — Aplikasi Validasi Sampel Kuta Utara (2018 & 2026)
==========================================================================
Konfigurasi ringan tanpa ketergantungan file raster GeoTIFF besar (~500 MB)
agar aplikasi dapat langsung dijalankan & diverifikasi ulang via GitHub.
"""

from pathlib import Path

# ============================================================================
# PATH LOKAL RELATIF
# ============================================================================
PROJECT_ROOT = Path(__file__).parent
DATA_DIR = PROJECT_ROOT / "data"
BOUNDARY_DIR = DATA_DIR / "boundary"
TRAINING_DIR = DATA_DIR / "training"

KUTA_UTARA_BOUNDARY = BOUNDARY_DIR / "kuta_utara_boundary.geojson"
KU_SAMPLES_2018 = TRAINING_DIR / "kuta_utara_samples_2018.geojson"
KU_SAMPLES_2026 = TRAINING_DIR / "kuta_utara_samples_2026.geojson"

# ============================================================================
# KELAS TUTUPAN LAHAN KUTA UTARA (5 KELAS, TANPA BADAN AIR)
# ============================================================================
KU_LULC_CLASSES = {
    1: "Sawah",
    2: "Hutan / Kebun",
    3: "Lahan Terbangun / Vila",
    4: "Tanah Terbuka / Konstruksi",
    5: "Semak / Rumput / Lahan Kering",
}

# ============================================================================
# METADATA GRID RASTER MASTER (IDENTIK DENGAN features_2018.tif / 2026.tif)
# ============================================================================
MASTER_CRS = "EPSG:32750"
MASTER_ORIGIN_X = 289250.0
MASTER_ORIGIN_Y = 9088800.0
MASTER_PIXEL_SIZE = 10.0
MASTER_WIDTH = 1816
MASTER_HEIGHT = 6749

# ============================================================================
# URL BASEMAP RESOLUSI TINGGI (ESRI WAYBACK & EOX SENTINEL-2 CLOUDLESS)
# ============================================================================
WAYBACK_2018_URL = (
    "https://wayback.maptiles.arcgis.com/arcgis/rest/services/"
    "World_Imagery/WMTS/1.0.0/default028mm/MapServer/tile/23448/{z}/{y}/{x}"
)
WAYBACK_2017_URL = (
    "https://wayback.maptiles.arcgis.com/arcgis/rest/services/"
    "World_Imagery/WMTS/1.0.0/default028mm/MapServer/tile/577/{z}/{y}/{x}"
)
WAYBACK_2020_CLEAR_URL = (
    "https://wayback.maptiles.arcgis.com/arcgis/rest/services/"
    "World_Imagery/WMTS/1.0.0/default028mm/MapServer/tile/32645/{z}/{y}/{x}"
)
EOX_S2_CLOUDLESS_2018_URL = (
    "https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless-2018_3857/default/g/{z}/{y}/{x}.jpg"
)
WAYBACK_2026_URL = (
    "https://wayback.maptiles.arcgis.com/arcgis/rest/services/"
    "World_Imagery/WMTS/1.0.0/default028mm/MapServer/tile/3692/{z}/{y}/{x}"
)
