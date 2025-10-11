from datetime import datetime
from airflow.sdk import dag, task, Metadata, Asset

my_asset = Asset('my_asset')

@dag(
    dag_id='asset_producer_dag',
    start_date=datetime(2025, 1, 1),
    schedule=None,
    catchup=False,
    tags=['asset'],
)
def asset_producer():
    @task(outlets=[my_asset])
    def produce_asset():
        print("Producing the asset: my_asset")

    @task(outlets=[my_asset])
    def attach_extra_metadata():
        num = 45
        # Yield metadata to be attached to the asset event
        yield Metadata(my_asset, {'my_num': num})
        return num

    produce_asset() >> attach_extra_metadata()

asset_producer()
