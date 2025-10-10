from airflow.sdk import DAG
from datetime import datetime
from airflow.providers.standard.operators.python import PythonOperator

with DAG(
    dag_id="map_method_dag",
    start_date=datetime(2023, 1, 1),
    schedule="@daily",
    catchup=False,
) as dag:

    start = PythonOperator(
        task_id="start",
        python_callable=lambda: ['/usr/folder_a/, /usr/folder_b/, /usr/folder_c/']
    )

    new_list= start.output.map(lambda folder: folder + 'data/')

    end = PythonOperator(
        task_id="end",
        python_callable=lambda new_list: print([list for list in new_list]),
        op_args=[new_list]
    )