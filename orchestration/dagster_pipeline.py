from dagster import op, job
import subprocess
from pathlib import Path

@op
def scrape_telegram():
    print("Running Telegram Scraper...")
    subprocess.run(["python", "scripts/scrape_telegram.py"], check=False)
@op
def run_yolo():
    print("Running YOLO Detection...")
    subprocess.run(["python", "scripts/yolo_detect.py"], check=False)
@op
def run_dbt():
    project_dir = Path(__file__).resolve().parents[1] / "medical_warehouse"
    subprocess.run(["dbt", "run"], cwd=str(project_dir), check=False)
@job
def telegram_analytics_pipeline():
    scrape_telegram()
    run_yolo()
    run_dbt()

DATABASE_URL = "postgresql://postgres:1988Elshu.10@db.caatdrkrmnaonvnstwyh.supabase.co:5432/postgres"

@op(out=Out(pd.DataFrame))
def analytics_summary():
    """
    Pulls transformed DBT data and produces analytics summaries:
    - Top products
    - Channel activity
    - Visual content stats
    """
    engine = sqlalchemy.create_engine(DATABASE_URL)
    top_products_query = "SELECT product_name, COUNT(*) as sales_count FROM products GROUP BY product_name ORDER BY sales_count DESC LIMIT 10;"
    channel_activity_query = "SELECT channel_name, COUNT(*) as messages FROM telegram_messages GROUP BY channel_name ORDER BY messages DESC LIMIT 10;"
    visual_content_query = "SELECT media_type, COUNT(*) as count FROM image_detections GROUP BY media_type;"

    top_products = pd.read_sql(top_products_query, engine)
    channel_activity = pd.read_sql(channel_activity_query, engine)
    visual_content = pd.read_sql(visual_content_query, engine)
    analytics = {
        "top_products": top_products,
        "channel_activity": channel_activity,
        "visual_content": visual_content
    }
    
    print("Analytics summary generated successfully")
    return analytics
@job
def telegram_analytics_pipeline():
    dbt_result = run_dbt()
    yolo_result = run_yolo()
    telegram_result = scrape_telegram()
    analytics_summary()