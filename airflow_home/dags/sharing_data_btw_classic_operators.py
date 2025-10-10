from airflow.sdk import DAG
from airflow.providers.standard.operators.python import PythonOperator
from airflow.providers.standard.operators.bash import BashOperator
from datetime import datetime

with DAG(
    dag_id="sharing_data_btw_classic_operators",
    start_date=datetime(2023, 1, 1),
    schedule="@daily",
    catchup=False,
) as dag:
    push_task = PythonOperator(
        task_id="push",
        python_callable=lambda: 105
    )

    bash_task = BashOperator(
        task_id="print",
        bash_command=f'echo "The pushed value is: {{ push.output }}"'
    )

    push_task >> bash_task