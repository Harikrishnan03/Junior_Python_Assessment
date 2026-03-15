# Junior Python Developer Assessment

## 1. How to Run the Application

**Requirements:** Python 3.8+

Clone the repo and set up the virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

**Step 1 - Set up the database:**
```bash
cd app
python db.py
```
This creates the tables and loads all the sample data in.

**Step 2 - Start the API:**
```bash
uvicorn api:app --reload
```
Then open your browser:
- `http://127.0.0.1:8000/customers/1` — returns a customer and their orders
- `http://127.0.0.1:8000/docs` — interactive page to test the API

**Step 3 - Run the ETL export:**
```bash
python etl.py
```
A CSV file will appear in the `output/` folder.

---

## 2. My Choices and Reasoning

I went with **SQLite** because I've used it before and it works well for a project like this — no installation needed, just a single file. If this were a production system I'd switch to PostgreSQL, but SQLite kept things simple and easy to run locally.

I picked **FastAPI** for the API because I've used it before and I'm comfortable with it. I also like that it gives you a docs page at `/docs` automatically which makes testing endpoints really easy without needing Postman or anything extra.

I used Python's `sqlite3` module directly rather than an ORM like SQLAlchemy. I wanted to keep the SQL queries visible and easy to follow — I felt that was cleaner for a project this size.

To make the database script repeatable I used `CREATE TABLE IF NOT EXISTS` and `INSERT OR IGNORE`. That way you can run `db.py` as many times as you want and it won't create duplicates or throw errors.

---

## 3. Application Flow

The sample data lives in `db.py` as hardcoded tuples. When you run it, it creates the customers and orders tables and loads everything in.

The API connects to that same database. When you hit `GET /customers/1` it looks up the customer and fetches all their orders, then returns everything together as JSON. If the customer ID doesn't exist it returns a 404.

The ETL script queries the database directly. It joins customers and orders, filters for active customers only, then transforms the data — combining first name and surname into `full_name` and calculating `total_value` as quantity times unit price. The result gets written to a timestamped CSV in the `output/` folder so each run creates a new file and nothing gets overwritten.

---

## 4. What I Would Improve

The main thing I'd add is proper logging to the ETL script. Right now it just prints to the terminal, which is fine when running it manually but not great when it's running on a schedule. I'd want a log file that records when each run happened, how many rows were processed, and whether anything went wrong.

I'd also add tests using `pytest` — especially for the ETL transform logic to make sure the name concatenation and total value calculations are always correct.

And I'd move the database path into a `.env` file rather than hardcoding it, which would make it easier to switch between a local setup and a live environment.

If this were deployed to AWS, I would run the ETL script as a Lambda function triggered by EventBridge on a schedule, save the CSV exports to S3, and host the API using API Gateway. I would use CloudWatch to monitor logs and get alerts if anything fails.