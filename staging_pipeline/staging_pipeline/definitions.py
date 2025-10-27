# This file goes at: dagster_demo/staging_pipeline/staging_pipeline/definitions.py
from dagster import Definitions
from .assets import all_assets  # Import the list of assets from assets.py

defs = Definitions(
    assets=all_assets,
)


