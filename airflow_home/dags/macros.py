from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator
from datetime import datetime

def days_to_now(data_interval_start, start_date):
    return (data_interval_start - start_date).days

with DAG(
    dag_id='macros_dag',
    schedule='@daily',
    start_date=datetime(2025, 1, 1),
    catchup=False,
    user_defined_macros={'days_to_now': days_to_now},
) as dag:
    run_script = BashOperator(
        task_id='print_days_since_start',
        bash_command='echo "Days since {{ dag.start_date }} is {{ days_to_now(data_interval_start, dag.start_date) }}"',
)