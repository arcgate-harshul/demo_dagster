# This file goes at: dagster_demo/definitions.py
from dagster import Definitions, asset, OpExecutionContext, AssetKey, SourceAsset

# --- Import your REAL code ---
from prod_code.test import run_prod_logic
from stage_code.test import run_stage_logic

# --- Define the PRODUCTION asset ---
@asset
def my_test_asset(context: OpExecutionContext):
    """
    This is the PRODUCTION asset.
    It calls the raw logic from the 'prod_code' folder.
    """
    context.log.info("Dagster asset 'my_test_asset' (PROD) is running...")
    run_prod_logic()
    context.log.info("Dagster asset 'my_test_asset' (PROD) finished.")


# --- Define the STAGING asset ---
# This is the "naming convention" you mentioned.
# We give it a key_prefix to put it in a "staging" group
@asset(
    key_prefix="staging"
)
def my_test_asset_staging(context: OpExecutionContext):
    """
    This is the STAGING asset.
    Its key is "staging/my_test_asset_staging", but it runs the
    same logic file.
    """
    context.log.info("Dagster asset 'staging/my_test_asset' is running...")
    run_stage_logic()
    context.log.info("Dagster asset 'staging/my_test_asset' finished.")


# Combine them into one set of definitions
defs = Definitions(
    assets=[my_test_asset, my_test_asset_staging]
)
