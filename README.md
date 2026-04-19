# Acunor Cloud Engineering PoC: Scalable Data Pipelines with Databricks and Azure

This PoC demonstrates building scalable data pipelines using Databricks and Azure. It showcases data ingestion, transformation, and analysis using PySpark within a Databricks environment. The infrastructure is provisioned using Terraform.

## Components:

*   **Data Source:**  (Mocked in the code for brevity)
*   **Ingestion:** Azure Data Factory (Orchestrates the data pipeline - simulated in code)
*   **Processing:** Databricks (Processes the data using PySpark)
*   **Storage:** Azure Data Lake Storage Gen2 (Simulated in code)
*   **Analysis:**  Databricks Notebooks (Provides analytics and visualization capabilities - not fully implemented in this PoC)

## Prerequisites:

*   Terraform installed
*   Python 3.6+
*   Pip
*   An Azure subscription
*   Databricks workspace (Details required for successful deployment)

## Setup and Execution:

1.  **Clone the repository.**
2.  **Configure Terraform:** Update `terraform/main.tf` with appropriate values for your Azure subscription and resource group.  (Currently only creates resource group)
3.  **Initialize Terraform:** `terraform init`
4.  **Apply Terraform:** `terraform apply`
5.  **Install Python Dependencies:** `pip install -r requirements.txt`
6.  **Run Unit Tests:** `make test`

## Makefile Targets

*   `test`: Runs the unit tests using pytest.

## Limitations

This is a simplified PoC.  Key limitations include:

*   **Data Source:** The actual data source is mocked. Data ingestion needs to be implemented.
*   **Azure Data Factory:** Orchestration is currently simulated.  A real implementation requires deploying and configuring Azure Data Factory pipelines.
*   **Databricks Notebooks:** Analytics and visualization with Databricks notebooks are not fully implemented.
*   **Error Handling:**  Basic error handling is included, but more robust error handling is needed for production environments.
*   **Security:** Security aspects are not fully covered in this PoC and need to be addressed in a production environment. This involves securing access to Azure resources and Databricks clusters using appropriate authentication and authorization mechanisms.