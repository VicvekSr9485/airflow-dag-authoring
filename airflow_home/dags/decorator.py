from airflow.sdk import dag, task
from datetime import datetime

@dag(start_date=datetime(2023, 1, 1), schedule='@once', catchup=False)
def decorator_dag():
    @task(retries=3)
    def start(ti=None, ds=None):
        return "success"

    @task
    def choose_task(next_task: str):
        return next_task

    @task(retries=1)
    def success(**context): # for all contexts or context = get_current_context()
        print("Task succeeded!")
    
    @task
    def fail():
        print("Task failed!")

    choose_task(start()) >> [success(), fail()]

decorator_dag()
