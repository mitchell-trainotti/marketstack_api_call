# import pandas as pd
import requests
import pandas as pd
from google.cloud import bigquery
from dotenv import load_dotenv
import os

def configure():
    load_dotenv()


def getData():
  api_key = os.getenv('API_KEY')
  if api_key == None:
    api_key = input('api_key is blank please insert here: ')
  LIMIT = '25'
  EXCHANGE = 'NYSE'
  SYMBOLS = 'META,CBRE'
  endpoint = f'https://api.marketstack.com/v1/eod/latest'
  params = {
      'access_key': api_key,
      'limit': LIMIT,
      'exchange': EXCHANGE,
      'symbols': SYMBOLS,
      # 'offset':
  }

  print(endpoint)
  res = requests.get(endpoint, params)
  res.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)
  print(res)
  try:
      df = pd.DataFrame(res.json()['data'])
      return df
  except (requests.exceptions.JSONDecodeError, KeyError) as e:
      print(f"Could not parse API response: {e}")
      return pd.DataFrame()

# Store to BigQuery staging table
def store_to_bigquery(df):
    PROJECT_ID = os.getenv('PROJECT_ID')
    if PROJECT_ID == None:
        PROJECT_ID = input('PROJECT_ID is blank please insert here: ')
    DATASET_ID = "stocks"
    TABLE_ID = "closing_landing"
    FULL_TABLE_ID = f"{PROJECT_ID}.{DATASET_ID}.{TABLE_ID}"

    client = bigquery.Client(project=PROJECT_ID)

    job_config = bigquery.LoadJobConfig(write_disposition="WRITE_APPEND")

    job = client.load_table_from_dataframe(df, FULL_TABLE_ID, job_config=job_config)  # Make an API request.
    job.result()

def main():
    configure()
    df = getData()
    if not df.empty:
        store_to_bigquery(df)

if __name__ == "__main__":
    main()