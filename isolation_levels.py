from transactions import run_transaction

def run_sensitive_transaction(queries):
    run_transaction(queries, isolation_level="serializable")

def run_standard_transaction(queries):
    run_transaction(queries, isolation_level="read_committed")