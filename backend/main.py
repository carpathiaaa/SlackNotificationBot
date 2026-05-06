import logging
from datetime import datetime
from typing import Optional

from fastapi import FastAPI, Header, HTTPException, status

from backend import config
from backend.models import (
    CustomerRecord,
    CustomerWebhookPayload,
    ExpertRecord,
    ExpertWebhookPayload,
    ParticipantRecord,
    ParticipantWebhookPayload,
)
from backend.slack import post_to_slack

logger = logging.getLogger(__name__)

app = FastAPI(title="Pareto Slack Notification PoC")


def _check_secret(provided: Optional[str]) -> None:
    if provided != config.WEBHOOK_SHARED_SECRET:
        logger.warning("Rejected webhook request: invalid shared secret")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="invalid shared secret",
        )


def _fmt_value(value: Optional[str]) -> str:
    if value is None or value == "":
        return "(not provided)"
    return str(value)


def _fmt_timestamp(ts: datetime) -> str:
    return ts.isoformat()


def format_customer_message(record: CustomerRecord) -> str:
    return (
        ":bell: New early access request\n"
        "\n"
        f"Name: {_fmt_value(record.name)}\n"
        f"Work email: {_fmt_value(record.work_email)}\n"
        f"Company: {_fmt_value(record.company)}\n"
        f"Role: {_fmt_value(record.role)}\n"
        f"Company size: {_fmt_value(record.company_size)}\n"
        f"Biggest challenge: {_fmt_value(record.biggest_challenge)}\n"
        "\n"
        f"Submitted at: {_fmt_timestamp(record.created_at)}"
    )


def format_expert_message(record: ExpertRecord) -> str:
    return (
        ":bell: New expert network application\n"
        "\n"
        f"Full name: {_fmt_value(record.full_name)}\n"
        f"Work email: {_fmt_value(record.work_email)}\n"
        f"Current role & company: {_fmt_value(record.current_role_company)}\n"
        f"Area of expertise: {_fmt_value(record.area_of_expertise)}\n"
        f"Years of experience: {_fmt_value(record.years_of_experience)}\n"
        f"LinkedIn: {_fmt_value(record.linkedin_url)}\n"
        "\n"
        f"Submitted at: {_fmt_timestamp(record.created_at)}"
    )


def format_participant_message(record: ParticipantRecord) -> str:
    return (
        ":bell: New research participant signup\n"
        "\n"
        f"Full name: {_fmt_value(record.full_name)}\n"
        f"Email: {_fmt_value(record.email)}\n"
        f"Occupation: {_fmt_value(record.occupation)}\n"
        f"AI usage: {_fmt_value(record.ai_usage)}\n"
        f"Topics: {_fmt_value(record.topics)}\n"
        "\n"
        f"Submitted at: {_fmt_timestamp(record.created_at)}"
    )


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/webhook/customers")
def webhook_customers(
    payload: CustomerWebhookPayload,
    x_webhook_secret: Optional[str] = Header(default=None),
):
    _check_secret(x_webhook_secret)
    logger.info("Received customers webhook for record id=%s", payload.record.id)
    text = format_customer_message(payload.record)
    ok = post_to_slack(config.SLACK_WEBHOOK_CUSTOMERS, text)
    return {"ok": ok}


@app.post("/webhook/experts")
def webhook_experts(
    payload: ExpertWebhookPayload,
    x_webhook_secret: Optional[str] = Header(default=None),
):
    _check_secret(x_webhook_secret)
    logger.info("Received experts webhook for record id=%s", payload.record.id)
    text = format_expert_message(payload.record)
    ok = post_to_slack(config.SLACK_WEBHOOK_EXPERTS, text)
    return {"ok": ok}


@app.post("/webhook/participants")
def webhook_participants(
    payload: ParticipantWebhookPayload,
    x_webhook_secret: Optional[str] = Header(default=None),
):
    _check_secret(x_webhook_secret)
    logger.info("Received participants webhook for record id=%s", payload.record.id)
    text = format_participant_message(payload.record)
    ok = post_to_slack(config.SLACK_WEBHOOK_PARTICIPANTS, text)
    return {"ok": ok}
