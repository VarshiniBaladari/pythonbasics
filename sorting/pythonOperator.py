from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.empty import EmptyOperator
from datetime import datetime as dtime, timedelta


def extract_fn():
    print("Extraction")

def transform_fn(a1):
    print("Load a1, ", a1)

def load(p1,p2):
    print("Value of p1, ",p1)
    print("Value of p2, ",p2)

def_args = {
    "owner" : "airflow",
    "retries" : 0,
    "retry_delay": timedelta(minutes=1),
    "start_date" : dtime(2025,9,29)
}

with DAG("PythonOperator", default_args=def_args,catchup=False) as dag:
    start = EmptyOperator(task_id = "start")
    e = PythonOperator(task_id = "Extract", python_callable= extract_fn)
    t = PythonOperator(task_id="Transform", python_callable=transform_fn, op_args=["Transforming with Airflow"])
    l = PythonOperator(task_id="Load", python_callable=load,op_args=["Airflow","Execution"])
    end = EmptyOperator(task_id="end")

start >> e >> t >> l >> end