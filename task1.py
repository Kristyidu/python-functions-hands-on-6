"""
#You are given a list of bank transactions:

transactions = [
    {"id": 1, "amount": 200, "type": "deposit"},
    {"id": 2, "amount": 50, "type": "withdraw"},
    {"id": 3, "amount": 500, "type": "deposit"}
]

def filter_transactions(transactions, criteria):
    if amount >= 100:
        print("return")
    return "type"
filter_transactions ("amount", "type")
print(filter_transactions)

Requirement(s):
The function should return a list of transactions that match the given criteria.

1. If the criteria is a string field (e.g., "type": "deposit"), return only those transactions with the exact same type.
    filter_transactions(transactions, {"type": "deposit"})
 → Returns all deposit transactions

2.   If the criteria is a numeric field (e.g., "amount": 100), return all transactions where the value is greater than or equal to the given number.

filter_transactions(transactions, {"amount": 100})
 → Returns all transactions with amount ≥ 100


 Expected Output Examples:
print(filter_transactions(transactions, {"type": "deposit"}))
[{'id': 1, 'amount': 200, 'type': 'deposit'},
{'id': 3, 'amount': 500, 'type': 'deposit'}]

#print(filter_transactions(transactions, {"amount": 100}))
#[{'id': 1, 'amount': 200, 'type': 'deposit'},
#{'id': 3, 'amount': 500, 'type': 'deposit'}]
"""
from pprint import pprint
i = []
transactions = [
    {"id": 1, "amount": 200, "type": "deposit"},
    {"id": 2, "amount": 50, "type": "withdraw"},
    {"id": 3, "amount": 500, "type": "deposit"}
]

def filter_transactions(transactions, criteria):
	transaction_type = []
	if len(transactions) != 0:
		for transaction in transactions:
			if transaction["type"] == criteria:
				transaction_type.append(transaction)
			#	return transaction_type
			elif transaction["amount"] >= criteria:
				transaction_type.append(transaction)
		return transaction_type
	else:
		return "No transactions available"
			



pprint(filter_transactions(transactions,  100))
