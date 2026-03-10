import pandas as pd
from sqlalchemy import create_engine
import time

print("Loading CSV into memory...")
start_time = time.time()

# 1. Read the CSV file (Replace with your actual file name/path if needed)
df = pd.read_csv(r'C:\Users\RXS0126\OneDrive - Stanley Black & Decker\Desktop\SQLdataset\Covid Data.csv') 

# 2. Connect to your MySQL database
# Format: mysql+pymysql://root:R@#j200526@localhost:3306/database_name
engine = create_engine("mysql+pymysql://root:R%40%23j200526@localhost:3306/CovidDB")

print(f"CSV loaded in {round(time.time() - start_time, 2)} seconds. Pushing to MySQL in chunks...")

# 3. Push the data to MySQL automatically
# This handles the table creation AND inserts the data in batches of 10,000 rows
df.to_sql(name='patient_records', con=engine, if_exists='replace', index=False, chunksize=10000)

print(f"Data import complete! Total time: {round((time.time() - start_time) / 60, 2)} minutes.")
