from datetime import datetime
from airflow.sdk import dag, task, Asset

# Defines the assets used for the OR condition
asset_b = Asset('asset_b')
asset_c = Asset('asset_c')

@dag(
    dag_id='consumer_or_dag',
    start_date=datetime(2025, 1, 1),
    # This DAG runs if *either* asset_b OR asset_c is updated
    schedule=asset_b | asset_c,
    catchup=False,
    tags=['conditional_asset'],
)
def consumer_or_dag():
    @task(inlets=[asset_b, asset_c])
    def process_data_or(inlets=None):
        # The inlets dictionary will show which asset(s) were updated
        print("This task is triggered because one of the required assets was updated.")
        print("Triggering inlets:", inlets.keys())

    process_data_or()

consumer_or_dag()
