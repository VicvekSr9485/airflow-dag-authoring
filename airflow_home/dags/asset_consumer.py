from datetime import datetime
from airflow.sdk import dag, task, Asset

# Defines the same asset to create a data dependency
my_asset = Asset('my_asset')

# Creates a consumer DAG that is scheduled by the asset
@dag(
    dag_id='asset_consumer_dag',
    start_date=datetime(2025, 1, 1),
    # Schedule the DAG to run when the asset is updated
    schedule=[my_asset],
    catchup=False,
    tags=['asset'],
)
def asset_consumer():
    @task(inlets=[my_asset])
    def consume_asset(inlets=None):
        """
        Consumes the asset and prints its metadata.
        """
        if inlets:
            asset_event = inlets[my_asset]
            print(f"Asset '{asset_event.asset.name}' was updated.")
            print("Extra metadata:", asset_event.extra)
            # Access the specific metadata field
            my_num_value = asset_event.extra.get('my_num')
            print(f"The number from the producer is: {my_num_value}")
        else:
            print("No inlets found.")

    consume_asset()

asset_consumer()
