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
CREATE USER myuser WITH PASSWORD 'mypassword';
CREATE DATABASE mydb OWNER myuser;
GRANT ALL PRIVILEGES ON DATABASE mydb TO myuser;
GRANT ALL ON SCHEMA public TO myuser;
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
DB_HOST=localhost
DB_NAME=mydb
DB_USER=myuser
DB_PASSWORD=mypassword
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