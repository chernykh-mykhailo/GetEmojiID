"""MyshCode Support integration."""
from myshcode_support import SQLiteLedger
from myshcode_support.telegram import create_telegram_router

PROJECT = "getemojiid"


def build_router():
    ledger = SQLiteLedger("data/support.sqlite3")
    support = create_telegram_router(PROJECT, ledger, payment_support=True)
    async def close_ledger():
        ledger.close()
    support.shutdown.register(close_ledger)
    return support
