import subprocess
import logging
from datetime import datetime

# Master Pipeline Log setup
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - [MASTER PIPELINE] - %(message)s",
    handlers=[logging.FileHandler("pipeline.log"), logging.StreamHandler()]
)

def run_step(script_name):
    logging.info(f"Starting step: {script_name}...")
    result = subprocess.run(["python", script_name], capture_output=True, text=True)
    
    if result.returncode == 0:
        logging.info(f"✅ {script_name} completed successfully!")
        if result.stdout.strip():
            print(result.stdout.strip())
    else:
        logging.error(f"❌ Error in {script_name}:\n{result.stderr}")
        raise RuntimeError(f"Pipeline stopped due to error in {script_name}")

if __name__ == "__main__":
    start_time = datetime.now()
    logging.info("==========================================")
    logging.info("🚀 E-COMMERCE MASTER ETL PIPELINE STARTED")
    logging.info("==========================================")

    try:
        # Step 1: Extract, Clean, Validate & Generate Reports
        run_step("ecommerce_etl.py")

        # Step 2: Incremental Load into SQLite Data Warehouse
        run_step("incremental_load.py")

        duration = (datetime.now() - start_time).total_seconds()
        logging.info(f"🎉 ALL STEPS COMPLETED IN {duration:.2f} SECONDS!")
    except Exception as e:
        logging.error(f"Pipeline failed: {e}")
        