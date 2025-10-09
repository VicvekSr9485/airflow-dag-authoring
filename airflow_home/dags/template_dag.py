from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator
from datetime import datetime

with DAG(
    dag_id='templating_dag',
    schedule='@daily',
    start_date=datetime(2025, 1, 1),
    catchup=False,
    template_searchpath=['/Users/user/airflow-dag-authoring/airflow_home/include'],
) as dag:
    run_script = BashOperator(
        task_id='run_script',
        bash_command='scripts/script.sh'
    )
