import os

key = "youtube_project"
iv = "youtube_encyptyo"
salt = "youtube_AesEncryption"

#AWS Access And Secret key
aws_access_key = "tLLsFXEcfiRK0cvTe7EyTRUDV0wp3G1GbrFf3+oiubc="
aws_secret_key = "3qQccypoCsjQ2n+KNp7U8RqdOeeBDa2UdgC2jR/cRxyZl66aq1IUMXLNo8juwQvJ"
bucket_name = "project-de-1-mnish"
s3_customer_datamart_directory = "customer_data_mart"
s3_sales_datamart_directory = "sales_data_mart"
s3_source_directory = "sales_data/"
s3_error_directory = "sales_data_error/"
s3_processed_directory = "sales_data_processed/"


#Database credential
# MySQL database connection properties
database_name = "manishproject"
url = f"jdbc:mysql://localhost:3306/{database_name}"
properties = {
    "user": "root",
    "password": "RMk@260795",
    "driver": "com.mysql.cj.jdbc.Driver"
}

# Table name
customer_table_name = "customer"
product_staging_table = "product_staging_table"
product_table = "product"
sales_team_table = "sales_team"
store_table = "store"

#Data Mart details
customer_data_mart_table = "customers_data_mart"
sales_team_data_mart_table = "sales_team_data_mart"

# Required columns
mandatory_columns = ["customer_id","store_id","product_name","sales_date","sales_person_id","price","quantity","total_cost"]


# File Download location
local_directory = "E:\\0_BIG DATA\\PROJECT_5_MANISHKUMAR\\Z_PROJECT\\FROM_GIT\\project_1_s3_local\\spark_raw_data\\"
customer_data_mart_local_file = "E:\\0_BIG DATA\\PROJECT_5_MANISHKUMAR\\Z_PROJECT\\FROM_GIT\\project_1_s3_local\\customer_data_mart\\"
sales_team_data_mart_local_file = "E:\\0_BIG DATA\\PROJECT_5_MANISHKUMAR\\Z_PROJECT\\FROM_GIT\\project_1_s3_local\\sales_team_data_mart\\"
sales_team_data_mart_partitioned_local_file = "E:\\0_BIG DATA\\PROJECT_5_MANISHKUMAR\\Z_PROJECT\\FROM_GIT\\project_1_s3_local\\sales_partition_data\\"
error_folder_path_local = "E:\\0_BIG DATA\\PROJECT_5_MANISHKUMAR\\Z_PROJECT\\FROM_GIT\\project_1_s3_local\\error_files\\"
