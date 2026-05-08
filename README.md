# Databases and Information Systems Demo

## Installation
 
### 1. Install PostgreSQL
 
```bash
sudo apt update
sudo apt install postgresql postgresql-contrib -y
```
 
### 2. Set up the database
 
```bash
sudo -u postgres psql
```
 
```sql
CREATE USER <USERNAME> WITH PASSWORD '<PASSWORD>';
CREATE DATABASE mydb OWNER <USERNAME>;
GRANT ALL PRIVILEGES ON DATABASE mydb TO <USERNAME>;
GRANT ALL ON SCHEMA public TO <USERNAME>;
\q
```
 
### 3. Clone the repo and install dependencies
 
```bash
git clone <repo-url>
cd my_project
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```
 
### 4. Configure environment variables
 
Copy `.env.example` to `.env` and fill in your credentials:
 
```bash
cp .env.example .env
```
 
```
Fill in your local PostgreSQL credentials — see .env.example for the required fields.
```
 
### 5. Create the database tables
 
```bash
python setup_db.py
```
 
## Usage
 
Run the main entry point to see all features working together:
 
```bash
python multi_client.py
```
 
This will load data from `data/users.csv`, then simulate concurrent clients inserting and querying data — each using transactions with defined isolation levels.