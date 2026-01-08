from fastapi import APIRouter
from config.mongo import get_collection
from collections import defaultdict

router = APIRouter(prefix="/charts", tags=["analytics"])


@router.get("/metrics")
def metrics():
    c = get_collection()
    total = c.count_documents({})
    anomalies = c.count_documents({"final_is_anomalous": True})

    return {
        "total_transactions": total,
        "anomalies_detected": anomalies,
        "anomaly_rate": (anomalies / total) if total else 0,
        "unique_accounts": len(c.distinct("account_id"))
    }


@router.get("/transactions-by-hour")
def transactions_by_hour():
    c = get_collection()
    buckets = defaultdict(int)

    for d in c.find({}, {"timestamp_hour": 1}):
        buckets[d.get("timestamp_hour", 0)] += 1

    return [{"hour": h, "count": buckets[h]} for h in sorted(buckets)]


@router.get("/anomalies-by-hour")
def anomalies_by_hour():
    c = get_collection()
    buckets = defaultdict(int)

    for d in c.find(
        {"final_is_anomalous": True},
        {"timestamp_hour": 1}
    ):
        buckets[d.get("timestamp_hour", 0)] += 1

    return [{"hour": h, "count": buckets[h]} for h in sorted(buckets)]


@router.get("/risk-distribution")
def risk_distribution():
    c = get_collection()
    buckets = defaultdict(int)

    for d in c.find({}, {"final_risk_score": 1}):
        score = d.get("final_risk_score", 0)
        if score < 30:
            buckets["Low"] += 1
        elif score < 70:
            buckets["Medium"] += 1
        else:
            buckets["High"] += 1

    return [{"range": k, "count": v} for k, v in buckets.items()]


@router.get("/anomaly-reasons")
def anomaly_reasons():
    c = get_collection()
    buckets = defaultdict(int)

    for d in c.find(
        {"final_is_anomalous": True},
        {"reason": 1}
    ):
        buckets[d.get("reason", "Unknown")] += 1

    return [{"reason": k, "count": v} for k, v in buckets.items()]
