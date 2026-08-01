"""
Utility functions for creating visualizations & GeoJSON handling
"""
import json
import os

_GLOBAL_GEOJSON_CACHE = None

# Comprehensive mapping from Czech GADM names to clean English region names
CZECH_TO_ENGLISH_REGION = {
    'Praha': 'Prague',
    'Prague': 'Prague',
    'Hlavní město Praha': 'Prague',
    'Středočeský kraj': 'Central Bohemia',
    'Středočeský': 'Central Bohemia',
    'Jihočeský kraj': 'South Bohemia',
    'Jihočeský': 'South Bohemia',
    'Plzeňský kraj': 'Plzen',
    'Plzeňský': 'Plzen',
    'Karlovarský kraj': 'Karlovy Vary',
    'Karlovarský': 'Karlovy Vary',
    'Ústecký kraj': 'Usti nad Labem',
    'Ústecký': 'Usti nad Labem',
    'Liberecký kraj': 'Liberec',
    'Liberecký': 'Liberec',
    'Královéhradecký kraj': 'Hradec Kralove',
    'Královéhradecký': 'Hradec Kralove',
    'Pardubický kraj': 'Pardubice',
    'Pardubický': 'Pardubice',
    'Kraj Vysočina': 'Vysocina',
    'Vysočina': 'Vysocina',
    'Jihomoravský kraj': 'South Moravia',
    'Jihomoravský': 'South Moravia',
    'Olomoucký kraj': 'Olomouc',
    'Olomoucký': 'Olomouc',
    'Zlínský kraj': 'Zlin',
    'Zlínský': 'Zlin',
    'Moravskoslezský kraj': 'Moravia-Silesia',
    'Moravskoslezský': 'Moravia-Silesia'
}

def _init_geojson():
    """Load Czechia regions GeoJSON and standardize all feature NAME_1 properties to English"""
    global _GLOBAL_GEOJSON_CACHE
    geojson_paths = [
        'data/czechia_regions.geojson',
        'czechia_regions.geojson',
        'data/cze_adm1.geojson'
    ]

    for path in geojson_paths:
        if os.path.exists(path):
            try:
                with open(path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    # Translate feature NAME_1 to clean English
                    for feature in data.get('features', []):
                        props = feature.get('properties', {})
                        czech_name = props.get('NAME_1', '')
                        english_name = CZECH_TO_ENGLISH_REGION.get(czech_name, czech_name)
                        props['NAME_1'] = english_name
                    _GLOBAL_GEOJSON_CACHE = data
                    break
            except Exception as e:
                print(f"Error loading GeoJSON from {path}: {e}")

_init_geojson()

def load_geojson():
    if _GLOBAL_GEOJSON_CACHE is None:
        return None
    return json.loads(json.dumps(_GLOBAL_GEOJSON_CACHE))

def normalize_region_name(region_name):
    """Normalize region names to standardized English name"""
    if not region_name:
        return region_name
    return CZECH_TO_ENGLISH_REGION.get(region_name, region_name)
