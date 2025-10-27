# This file goes at: dagster_demo/prod_pipeline/prod_pipeline/assets.py
from dagster import asset, OpExecutionContext

# NO sys.path.append NEEDED.
# Dagster runs from 'dagster_demo' and can find 'prod_code'
from prod_code.test import run_prod_logic

@asset
def my_test_asset(context: OpExecutionContext):
    """
    This is the PRODUCTION asset.
    It calls the raw logic from the 'prod_code' folder.
    """
    context.log.info("Dagster asset 'my_test_asset' (PROD) is running...")
    
    # --- This is the call to your real code ---
    run_prod_logic()
    # ------------------------------------------
    
    context.log.info("Dagster asset 'my_test_asset' (PROD) finished.")

# This list is used by definitions.py
all_assets = [my_test_asset]

