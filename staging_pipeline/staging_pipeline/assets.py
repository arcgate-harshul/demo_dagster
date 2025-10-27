# This file goes at: dagster_demo/staging_pipeline/staging_pipeline/assets.py
from dagster import asset, OpExecutionContext

# NO sys.path.append NEEDED.
# Dagster runs from 'dagster_demo' and can find 'stage_code'
from stage_code.test import run_stage_logic

@asset
def my_test_asset(context: OpExecutionContext):
    """
    This is the STAGING asset.
    It calls the raw logic from the 'stage_code' folder.
    """
    context.log.info("Dagster asset 'my_test_asset' (STAGE) is running...")
    
    # --- This is the call to your real code ---
    run_stage_logic()
    # ------------------------------------------
    
    context.log.info("Dagster asset 'my_test_asset' (STAGE) finished.")

# This list is used by definitions.py
all_assets = [my_test_asset]

