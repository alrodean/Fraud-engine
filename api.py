import rules
import sqlite3
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()
DB_NAME = 'db_transaction.db'
def get_connection():
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()
    return connection, cursor


connection, cursor = get_connection()
cursor.execute("CREATE TABLE IF NOT EXISTS transactions ('id' TEXT PRIMARY KEY," \
                "'amount' FLOAT, 'time' TEXT, 'flag' INTEGER, 'status' TEXT)")
connection.commit()
connection.close()

class Transaction(BaseModel):
    
    id: str
    amount: float = Field(gt = 0)
    time: str = Field(pattern=r"^\d{4}$")


@app.post("/transactions")
def add_transaction(transaction: Transaction):
    if(int(transaction.time[:2])) >23 or (int(transaction.time[2:])) > 59:
        raise HTTPException(status_code=422, detail="Time must be between 0000 and 2359")
    data = transaction.model_dump()
    data['flag'] = 0
    data['status'] = []
    
    rules.check_flagged([data])
    rules.transact_time([data])
    rules.set_flags([data])

    connection, cursor = get_connection()
    cursor.execute("INSERT INTO transactions VALUES (?, ?, ?, ?, ?)", (transaction.id, transaction.amount, transaction.time, data['flag'], "; ".join(data['status'])))
    connection.commit()
    connection.close()

    return data

@app.get('/transactions')
def show_transactions():
    connection, cursor = get_connection()
    cursor.execute("SELECT * FROM transactions")
    rows = cursor.fetchall()
    connection.close()

    result = []
    for row in rows:
       item = {
           "id" : row[0],
           "amount" : row[1],
           "time" : row[2],
           "flag" : row[3],
           "status" : row[4].split("; ") if row[4] else []
           }
       result.append(item)
    return result
    


@app.get('/flagged')
def show_flagged():
    connection, cursor = get_connection()
    cursor.execute("SELECT * FROM transactions WHERE flag > 0")
    rows = cursor.fetchall()
    connection.close()

    result = []
    for row in rows:
           item = {
               "id" : row[0],
               "amount" : row[1],
               "time" : row[2],
               "flag" : row[3],
               "status" : row[4].split("; ") if row[4] else []
               }
           result.append(item)

    return result