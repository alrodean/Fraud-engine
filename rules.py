def over_10000(amount):
    return amount['amount'] > 10000

def just_below_limit(amount):
    return amount['amount'] >= 9000 and amount['amount'] <= 10000




def transact_time(time_of_transactions):
    for time_of_transaction in time_of_transactions:
        if (int(time_of_transaction['time']) >= 0 and int(time_of_transaction['time']) <= 600) and time_of_transaction['amount'] >= 5000:
            time_of_transaction['status'].append("Time of transaction between midnight and 6AM")

def set_flags(transaction):
    for trans in transaction:
        trans['flag'] = len(trans['status'])

def check_flagged(list_of_transactions):
    flagged = []
    for transaction in list_of_transactions:
        if over_10000(transaction):
            flagged.append(transaction)
            transaction['status'].append("Transaction over 10000")

        elif just_below_limit(transaction):
            flagged.append(transaction)
            transaction['status'].append("Transaction just under the limit")

    return flagged