from airflow.sdk import DAG
from airflow.providers.standard.operators.python import PythonOperator
from datetime import datetime

def sum(*args):
    total = 0
    for arg in args:
        total += arg
    print(f"The sum is: {total}")
    return total

with DAG(
    dag_id="templating_dag2",
    start_date=datetime(2023, 1, 1),
    schedule="@daily",
    catchup=False,
    render_template_as_native_obj=True
) as dag:

    sum_task = PythonOperator(
        task_id="sum_task",
        python_callable=sum,
        op_args="{{ dag_run.conf['numbers'] }}"
)
