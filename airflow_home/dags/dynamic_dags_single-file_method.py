from airflow.sdk import DAG, task
from datetime import datetime

def create_dag(file_name):
    with DAG(
        dag_id=f"dynamic_dag_{file_name}",
        start_date=datetime(2024, 1, 1),
        schedule="@daily",
        catchup=False,
    ) as dag:

        @task
        def process_file(file_name):
            return file_name
        
        @task
        def extract_file(file_name):
            return file_name

        @task
        def send_email(file_name):
            print(file_name)
            return file_name

        send_email(process_file(extract_file(file_name)))

    return dag

for file in ("file1.txt", "file2.txt", "file3.txt", "file4.csv"):
    globals()[f"dynamic_dag_{file}"] = create_dag(file)