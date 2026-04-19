import time
import random

class DataPipeline:
    def __init__(self):
        self.data_lake_path = "/mnt/datalake/raw_data"

    def ingest_data(self, source):
        """Simulates data ingestion from a source."""
        print(f"Ingesting data from {source}...")
        time.sleep(1)
        print("Data ingestion complete.")
        return [{"id": i, "value": random.randint(1, 100)} for i in range(10)]  # Mock data generated

    def transform_data(self, raw_data):
        """Transforms the raw data using PySpark-like operations."""
        print("Transforming data...")
        # Simulate PySpark transformations
        transformed_data = [{"id": item['id'], "value": item['value'] * 2} for item in raw_data]
        time.sleep(1)
        print("Data transformation complete.")
        return transformed_data

    def load_data(self, transformed_data):
        """Loads the transformed data into the data lake."""
        print(f"Loading data to {self.data_lake_path}...")
        time.sleep(1)
        print("Data load complete.")
        return True

    def run_pipeline(self, source):
        """Executes the entire data pipeline."""
        try:
            raw_data = self.ingest_data(source)
            transformed_data = self.transform_data(raw_data)
            self.load_data(transformed_data)
            return True
        except Exception as e:
            print(f"Error in data pipeline: {e}")
            return False

if __name__ == "__main__":
    pipeline = DataPipeline()
    pipeline.run_pipeline("Mocked API Source")