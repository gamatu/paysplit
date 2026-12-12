
from fastapi import FastAPI

from app.core.database import Base, engine

from app.models import (
    User,
    Wallet,
    Beneficiary,
    SplitRule,
    Transaction,
    LedgerEntry
)

from app.routes.auth import router as auth_router
from app.routes.wallets import router as wallet_router
from app.routes.beneficiaries import router as beneficiary_router
from app.routes.split_rules import router as split_rule_router
from app.routes.splits import router as split_router
Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="PaySplit API",
    description="Backend API for automated salary splitting",
    version="0.1.0"
)


# Register API routes
app.include_router(auth_router)
app.include_router(wallet_router)
app.include_router(beneficiary_router)
app.include_router(split_rule_router)
app.include_router(split_router)
@app.get("/")
def home():
    return {
        "message": "Welcome to PaySplit API",
        "status": "running",
        "version": "0.1.0"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "PaySplit"
    }

