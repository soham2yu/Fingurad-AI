from fastapi import APIRouter

router = APIRouter(prefix="/charts")

@router.get("/transactions-by-hour")
def transactions_by_hour():
    return []

@router.get("/anomalies-by-hour")
def anomalies_by_hour():
    return []

@router.get("/risk-distribution")
def risk_distribution():
    return []

@router.get("/anomaly-reasons")
def anomaly_reasons():
    return []
