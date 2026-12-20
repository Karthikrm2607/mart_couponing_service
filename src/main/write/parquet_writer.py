import traceback
from src.main.utility.logging_config import *
class ParquetWriter:
    def __init__(self,mode,data_format):
        self.mode = mode
        self.data_format = data_format

    def dataframe_writer(self,df, file_path):
        try:
            df.write.format(self.data_format)\
                .option("header", "true")\
                .mode(self.mode)\
                .option("path", file_path)\
                .save()
        except Exception as e:
            logger.error(f"Error writing the data : {str(e)}")
            traceback_message = traceback.format_exc()
            print(traceback_message)
            raise e
# #
# # import traceback
# # from src.main.utility.logging_config import *
# #
# # class ParquetWriter:
# #     def __init__(self, mode, data_format):
# #         self.mode = mode
# #         self.data_format = data_format
# #
# #     def dataframe_writer(self, df, file_path):
# #
# #             try:
# #                 logger.info(f"Writing DataFrame to Parquet file at: {file_path}")
# #                 df.write.format(self.data_format) \
# #                     .option("header", "true") \
# #                     .mode(self.mode) \
# #                     .option("path", file_path) \
# #                     .save()
# #                 logger.info("Write successful.")
# #             except Exception as e:
# #                 logger.error(f"Error writing the data: {str(e)}")
# #                 traceback_message = traceback.format_exc()
# #                 logger.error(f"Traceback:\n{traceback_message}")
# #                 raise e
#
# import traceback
# from pyspark.sql import SparkSession
#
# from resources.dev import config
# from src.main.transformations.jobs.main import *
# from src.main.utility.logging_config import *
# #
# # class ParquetWriter:
# #     def __init__(self, mode):
# #         self.mode = mode
# #
# #     def dataframe_writer(self, df, file_path):
# #         try:
# #             spark = SparkSession.builder.appName("ParquetWriter").getOrCreate()
# #             logger.info(f"Writing DataFrame to Parquet file at: {file_path}")
# #             df.write.format("parquet") \
# #                 .mode(self.mode) \
# #                 .option("path", file_path) \
# #                 .save()
# #             logger.info("Write successful.")
# #         except Exception as e:
# #             logger.error(f"Error writing the data: {str(e)}")
# #             traceback_message = traceback.format_exc()
# #             logger.error(f"Traceback:\n{traceback_message}")
# #             raise e
# #
# # # Usage
