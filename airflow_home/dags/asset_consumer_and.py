from datetime import datetime
from airflow.sdk import dag, task, Asset

# Define the same assets to create a data dependency
asset_a = Asset('asset_a')
asset_b = Asset('asset_b')

@dag(
    dag_id='consumer_and_dag',
    start_date=datetime(2025, 1, 1),
    # This DAG runs only after *both* asset_a AND asset_b have been updated
    schedule=asset_a & asset_b,
    catchup=False,
    tags=['conditional_asset'],
)
def consumer_and_dag():
    @task(inlets=[asset_a, asset_b])
    def process_data(inlets=None):
        print("This task is triggered because both asset_a and asset_b were updated.")
        # Access inlets to see which assets triggered the run
        print("Triggering inlets:", inlets.keys())

    process_data()

consumer_and_dag()
