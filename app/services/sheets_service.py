"""
Google Sheets Integration & Local Spreadsheet Sync Service
Logs contact inquiries to local CSV spreadsheet and forwards to Google Sheets Webhook when configured.
"""

import csv
import logging
import os
import json
import urllib.request
from datetime import datetime, timezone
from app.config import settings
from app.models.contact import ContactInquiryDB

logger = logging.getLogger("khandelia.sheets")

CSV_FILE_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "data", "inquiries_sheet.csv")


class SheetsService:
    @staticmethod
    def sync_inquiry(inquiry: ContactInquiryDB) -> bool:
        """
        Synchronizes inquiry data to:
        1. Local CSV Spreadsheet (data/inquiries_sheet.csv)
        2. Remote Google Sheets Webhook (if GOOGLE_SHEETS_WEBHOOK_URL is configured)
        """
        # 1. Local CSV Spreadsheet Sync
        try:
            os.makedirs(os.path.dirname(CSV_FILE_PATH), exist_ok=True)
            file_exists = os.path.exists(CSV_FILE_PATH)
            
            with open(CSV_FILE_PATH, mode="a", newline="", encoding="utf-8-sig") as csv_file:
                fieldnames = [
                    "Timestamp (UTC)",
                    "Inquiry ID",
                    "Full Name",
                    "Email Address",
                    "Inquiry Type",
                    "Message",
                    "Client IP",
                    "User Agent"
                ]
                writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
                if not file_exists:
                    writer.writeheader()
                
                timestamp_str = inquiry.created_at.strftime("%Y-%m-%d %H:%M:%S UTC") if inquiry.created_at else datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
                writer.writerow({
                    "Timestamp (UTC)": timestamp_str,
                    "Inquiry ID": inquiry.id,
                    "Full Name": inquiry.full_name,
                    "Email Address": inquiry.email,
                    "Inquiry Type": inquiry.inquiry_type,
                    "Message": inquiry.message.replace("\r", " ").replace("\n", " "),
                    "Client IP": inquiry.ip_address or "N/A",
                    "User Agent": (inquiry.user_agent or "N/A")[:120]
                })
            logger.info(f"[LOCAL SHEET SYNC] Inquiry #{inquiry.id} appended to {CSV_FILE_PATH}")
        except Exception as err:
            logger.error(f"[LOCAL SHEET ERROR] Failed writing inquiry #{inquiry.id} to CSV: {err}")

        # 2. Remote Google Sheets Webhook Integration
        webhook_url = getattr(settings, "GOOGLE_SHEETS_WEBHOOK_URL", "").strip()
        if webhook_url:
            try:
                payload = {
                    "timestamp": inquiry.created_at.strftime("%Y-%m-%d %H:%M:%S UTC") if inquiry.created_at else datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
                    "inquiry_id": inquiry.id,
                    "full_name": inquiry.full_name,
                    "email": inquiry.email,
                    "inquiry_type": inquiry.inquiry_type,
                    "message": inquiry.message,
                    "ip_address": inquiry.ip_address or "N/A"
                }
                data_bytes = json.dumps(payload).encode("utf-8")
                req = urllib.request.Request(
                    webhook_url,
                    data=data_bytes,
                    headers={"Content-Type": "application/json"},
                    method="POST"
                )
                with urllib.request.urlopen(req, timeout=8) as response:
                    status_code = response.getcode()
                    logger.info(f"[GOOGLE SHEETS WEBHOOK SUCCESS] Status {status_code} for inquiry #{inquiry.id}")
                    return True
            except Exception as err:
                logger.warning(f"[GOOGLE SHEETS WEBHOOK ERROR] Could not post to Google Sheets webhook: {err}")
                return False
        else:
            logger.debug("[GOOGLE SHEETS WEBHOOK] GOOGLE_SHEETS_WEBHOOK_URL not configured, skipped.")
            return True

