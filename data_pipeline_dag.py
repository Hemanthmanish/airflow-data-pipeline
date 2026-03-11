from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

dag = DAG(
    'data_pipeline',
    start_date=datetime(2024,1,1),
    schedule_interval='@daily'
)

task1 = BashOperator(
    task_id='run_etl',
    bash_command='python etl_pipeline.py',
    dag=dag
)
