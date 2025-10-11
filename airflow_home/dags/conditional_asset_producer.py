from datetime import datetime
from airflow.sdk import dag, task, Asset

# Defines the assets
asset_a = Asset('asset_a')
asset_b = Asset('asset_b')
asset_c = Asset('asset_c')

@dag(
    dag_id='producers',
    start_date=datetime(2025, 1, 1),
    schedule=None,  # Not scheduled, manually triggered
    catchup=False,
    tags=['conditional_asset'],
)
def asset_producers():
    @task(outlets=[asset_a])
    def produce_asset_a():
        print("Asset A is being produced.")

    @task(outlets=[asset_b])
    def produce_asset_b():
        print("Asset B is being produced.")

    @task(outlets=[asset_c])
    def produce_asset_c():
        print("Asset C is being produced.")

    produce_asset_a()
    produce_asset_b()
    produce_asset_c()

asset_producers()
