# import csv
#
# with open('E:\\0_BIG DATA\\PROJECT_5_MANISHKUMAR\\Z_PROJECT\\FROM_GIT\\project_1_s3_local\\file_from_s3\\employee_file.csv', 'r', encoding='utf-8') as file:
#     reader = csv.reader(file)
#
#     # Read the header row
#     header = next(reader)
#
#     # Print column names
#     print(header)
#
#     # Iterate over the data rows
#     for row in reader:
#         print(row)

if not self._cnx or self._cnx.is_closed():
    self._cnx.reconnect()