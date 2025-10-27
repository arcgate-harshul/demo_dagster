# This file goes at: dagster_demo/master_definitions.py
from dagster import Definitions, load_assets_from_modules

# Import the modules that *contain* the @asset functions
from prod_pipeline.prod_pipeline import assets as prod_assets_module
from staging_pipeline.staging_pipeline import assets as stage_assets_module

# --- Load all assets from the prod module ---
prod_asset_list = load_assets_from_modules([prod_assets_module])

# --- Load all assets from the stage module AND add a prefix ---
stage_asset_list = load_assets_from_modules(
    [stage_assets_module],
    key_prefix="staging"  # This will rename "my_test_asset" to "staging/my_test_asset"
)

# Combine them into one set of definitions
defs = Definitions(
    assets=[*prod_asset_list, *stage_asset_list]
)
