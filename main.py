
import os
import requests
from dotenv import load_dotenv
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from database import create_table, insert_sales

load_dotenv()

API_URL = "http://api.petpooja.com/V1/orders/get_sales_data/"

PARAMS = {
    "app_key": os.getenv("APP_KEY"),
    "app_secret": os.getenv("APP_SECRET"),
    "access_token": os.getenv("ACCESS_TOKEN"),
    "restID": os.getenv("REST_ID"),
    "from_date": os.getenv("FROM_DATE"),
    "to_date": os.getenv("TO_DATE")
}


def get_session():
    session = requests.Session()

    retry = Retry(
        total=3,
        backoff_factor=1,
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["GET"]
    )

    adapter = HTTPAdapter(max_retries=retry)
    session.mount("http://", adapter)
    session.mount("https://", adapter)

    return session


def fetch_sales_data():
    try:
        session = get_session()

        response = session.get(
            API_URL,
            params=PARAMS,
            timeout=30
        )

        response.raise_for_status()

        data = response.json()

        print("\n========== API RESPONSE ==========")

        import json
        print(json.dumps(data, indent=4))

        print("========== END RESPONSE ==========\n")

        return data

    except requests.exceptions.RequestException as e:
        print("API request failed:", e)

    except ValueError:
        print("Invalid JSON response received.")

    return None


def normalize_key(key):
    return str(key).lower().replace("_", "").replace(" ", "")


def get_value(record, *possible_names):
    normalized = {
        normalize_key(k): v
        for k, v in record.items()
    }

    for name in possible_names:
        value = normalized.get(normalize_key(name))

        if value is not None:
            return value

    return None



def extract_records(data):

    
    if isinstance(data, list):

        if all(isinstance(item, dict) for item in data):
            return data

        for item in data:
            result = extract_records(item)
            if result:
                return result

    
    elif isinstance(data, dict):

        for value in data.values():

            if isinstance(value, (list, dict)):

                result = extract_records(value)

                if result:
                    return result

    return []


def process_sales_data(data):
    records = extract_records(data)
    processed_records = []

    for sale in records:

        receipt_date = get_value(
            sale, "Receipt Date", "receipt_date"
        )

        transaction_time = get_value(
            sale, "Transaction Time", "transaction_time"
        )

        processed_records.append((
            get_value(sale, "Receipt number", "receipt_number"),
            receipt_date,
            transaction_time,
            get_value(sale, "Invoice amount", "invoice_amount"),
            get_value(sale, "Tax amount", "tax_amount"),
            get_value(sale, "Discount amount", "discount_amount"),
            get_value(sale, "Round off", "round_off"),
            get_value(sale, "Net sale", "net_sale"),
            get_value(sale, "Payment mode", "payment_mode"),
            get_value(sale, "Order type", "order_type"),
            get_value(sale, "Transaction status", "transaction_status")
        ))

    return processed_records


def main():
    print("Starting sales data extraction...")

    create_table()

    data = fetch_sales_data()

    if data is None:
        return

    records = process_sales_data(data)

    if records:
        insert_sales(records)
    else:
        print("No sales records found.")
        print("Check the API response structure and field names.")


if __name__ == "__main__":
    main()
