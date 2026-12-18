# Petpooja Sales Data Extraction

## Project Overview
This project fetches sales transaction data from the Petpooja API, processes the JSON response, and stores the extracted sales records in an SQLite database.

## Technologies Used
- Python
- Requests
- SQLite
- Python-Dotenv

## Project Structure

```text
Petpooja_Sales_Extraction/
├── main.py
├── database.py
├── check_database.py
├── sales_data.db
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Features
- Fetches sales data from the Petpooja API.
- Processes and maps API response fields.
- Stores sales transactions in an SQLite database.
- Implements API retry handling.
- Supports database record verification.

## Database Structure

**Table:** `sales_data`

| Column | Data Type |
|---|---|
| id | INTEGER |
| receipt_number | TEXT |
| sale_date | TEXT |
| transaction_time | TEXT |
| sale_amount | REAL |
| tax_amount | REAL |
| discount_amount | REAL |
| round_off | REAL |
| net_sale | REAL |
| payment_mode | TEXT |
| order_type | TEXT |
| transaction_status | TEXT |

## Installation and Setup

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate to the project folder:

```bash
cd Petpooja_Sales_Extraction
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment.

Windows:

```bash
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Create a `.env` file and configure the required API credentials and parameters:

```env
APP_KEY=your_app_key
APP_SECRET=your_app_secret
ACCESS_TOKEN=your_access_token
REST_ID=your_restaurant_id
FROM_DATE=2025-05-03 00:00:00
TO_DATE=2025-05-30 23:59:19
```

## Run the Project

Execute the main script:

```bash
python main.py
```

## Verify Database Records

Run:

```bash
python check_database.py
```

## Output

The extracted sales transactions are stored in the SQLite database file:

`sales_data.db`

**Note:** API credentials are not included in this repository. Configure your own valid credentials in the `.env` file before running the extraction script.