import findspark
findspark.init()
from pyspark.sql import SparkSession
from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from src.main.utility.logging_config import *
#
# def spark_session():
#     spark = SparkSession.builder.master("local[*]") \
#         .appName("manish_spark2")\
#         .config("spark.driver.extraClassPath","E:\\0_BIG DATA\\PROJECT_5_MANISHKUMAR\\Z_PROJECT\\FROM_GIT\\mysql-connector-j-8.2.0\\mysql-connector-j-8.2.0\\mysql-connector-j-8.2.0.jar")\
#         # .config("spark.driver.extraClassPath", "E:\\0_BIG DATA\\PROJECT_5_MANISHKUMAR\\Z_PROJECT\\FROM_GIT\\mysql-connector-j-8.2.0.tar.gz") \
#         .getOrCreate()
#     logger.info("spark session %s",spark)
#     return spark

# import findspark
# findspark.init()
# from pyspark.sql import SparkSession
# from src.main.utility.logging_config import *

def spark_session():
    spark = SparkSession.builder.master("local[*]") \
        .appName("manish_spark2")\
        .config("spark.driver.extraClassPath", "E:\\0_BIG DATA\\PROJECT_5_MANISHKUMAR\\Z_PROJECT\\FROM_GIT\\mysql-connector-j-8.2.0\\mysql-connector-j-8.2.0\\mysql-connector-j-8.2.0.jar") \
        .getOrCreate()
    logger.info("spark session %s", spark)
    return spark



