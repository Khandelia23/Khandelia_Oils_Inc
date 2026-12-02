"""
Email Dispatch & Notification Service for Inquiries
Dual-Account Corporate SMTP with Automatic Quota Failover, Brand-Themed HTML Layouts,
Owner Notifications (Testing: itchd.kogm@gmail.com), and User Confirmations (Testing: khandelia@yopmail.com).
"""

import os
import smtplib
import logging
import email.utils
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage
from datetime import datetime, timezone
from app.config import settings
from app.models.contact import ContactInquiryDB

logger = logging.getLogger("khandelia.email")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
_OPTIMIZED_LOGO = os.path.join(BASE_DIR, "app", "static", "images", "website_logo_email.png")
LOGO_PATH = _OPTIMIZED_LOGO if os.path.exists(_OPTIMIZED_LOGO) else os.path.join(BASE_DIR, "app", "static", "images", "website_logo.png")


class EmailService:
    @staticmethod
    def _build_owner_notification_html(inquiry: ContactInquiryDB) -> str:
        """
        Builds the Owner Notification HTML email matching the exact executive design
        with Forest Green (#174D35), Canola Gold (#E9B832), Warm White (#F5F2E8).
        Strictly inline-CSS styled with constrained 160px logo for email-client safety.
        """
        created_str = (
            inquiry.created_at.strftime("%B %d, %Y at %I:%M %p UTC")
            if inquiry.created_at
            else datetime.now(timezone.utc).strftime("%B %d, %Y at %I:%M %p UTC")
        )
        safe_message = (inquiry.message or "").replace("\n", "<br>")

        return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>New Website Inquiry — Khandelia Oils Inc.</title>
  <style>
    body {{ margin: 0; padding: 0; background-color: #F5F2E8; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; }}
    table {{ border-collapse: collapse; mso-table-lspace: 0pt; mso-table-rspace: 0pt; }}
    img {{ -ms-interpolation-mode: bicubic; border: 0; outline: none; text-decoration: none; }}
  </style>
</head>
<body style="margin: 0; padding: 0; background-color: #F5F2E8; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; color: #17231C; -webkit-font-smoothing: antialiased;">
  <!-- Full Background Wrapper -->
  <table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="background-color: #F5F2E8; width: 100%; margin: 0; padding: 30px 10px;">
    <tr>
      <td align="center" style="padding: 0;">
        <!-- Centered Fixed-Width 600px Container -->
        <table role="presentation" width="600" border="0" cellspacing="0" cellpadding="0" style="width: 100%; max-width: 600px; margin: 0 auto; background-color: #FFFFFF; border-radius: 12px; overflow: hidden; border: 1px solid rgba(23, 77, 53, 0.15); box-shadow: 0 4px 20px rgba(22, 43, 32, 0.08);">
          
          <!-- Corporate Brand Header -->
          <tr>
            <td align="center" style="background-color: #174D35; background: linear-gradient(135deg, #174D35 0%, #113625 100%); padding: 28px 24px 22px; text-align: center; border-bottom: 4px solid #E9B832;">
              <table role="presentation" border="0" cellspacing="0" cellpadding="0" align="center" style="margin: 0 auto;">
                <tr>
                  <td align="center" style="text-align: center; padding-bottom: 4px;">
                    <div style="font-family: Georgia, 'Times New Roman', serif; font-size: 26px; font-weight: 700; color: #FFFFFF; letter-spacing: 0.04em; text-transform: uppercase; line-height: 1.2;">
                      Khandelia <span style="color: #E9B832;">Oils</span> Inc.
                    </div>
                    <div style="font-size: 11px; font-weight: 700; color: #E9B832; letter-spacing: 0.20em; text-transform: uppercase; margin-top: 5px; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;">
                      From Seed to Oil &bull; Alberta, Canada
                    </div>
                  </td>
                </tr>
                <tr>
                  <td align="center" style="padding-top: 12px; text-align: center;">
                    <span style="display: inline-block; background-color: rgba(233, 184, 50, 0.2); border: 1px solid #E9B832; color: #FAF8F5; font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.08em; padding: 4px 14px; border-radius: 999px; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;">
                      New Website Inquiry Received
                    </span>
                  </td>
                </tr>
              </table>
            </td>
          </tr>

          <!-- Main Body Content -->
          <tr>
            <td style="padding: 30px 32px 26px; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;">
              <h2 style="font-size: 18px; color: #174D35; margin: 0 0 18px 0; font-weight: 700; letter-spacing: -0.01em;">
                Contact Inquiry &bull; Details
              </h2>

              <!-- Details Table -->
              <table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="width: 100%; background-color: #FAF8F5; border: 1px solid rgba(23, 77, 53, 0.10); border-radius: 8px; margin-bottom: 22px; border-collapse: collapse;">
                <tr>
                  <td style="padding: 11px 16px; font-size: 13px; font-weight: 600; color: #556B5F; width: 130px; border-bottom: 1px solid rgba(23, 77, 53, 0.08); vertical-align: top;">Sender Name:</td>
                  <td style="padding: 11px 16px; font-size: 14px; color: #17231C; font-weight: 700; border-bottom: 1px solid rgba(23, 77, 53, 0.08); vertical-align: top;">{inquiry.full_name}</td>
                </tr>
                <tr>
                  <td style="padding: 11px 16px; font-size: 13px; font-weight: 600; color: #556B5F; border-bottom: 1px solid rgba(23, 77, 53, 0.08); vertical-align: top;">Email Address:</td>
                  <td style="padding: 11px 16px; font-size: 14px; color: #174D35; font-weight: 600; border-bottom: 1px solid rgba(23, 77, 53, 0.08); vertical-align: top;">
                    <a href="mailto:{inquiry.email}" style="color: #174D35; font-weight: 600; text-decoration: underline;">{inquiry.email}</a>
                  </td>
                </tr>
                <tr>
                  <td style="padding: 11px 16px; font-size: 13px; font-weight: 600; color: #556B5F; border-bottom: 1px solid rgba(23, 77, 53, 0.08); vertical-align: top;">Inquiry Type:</td>
                  <td style="padding: 11px 16px; font-size: 13px; border-bottom: 1px solid rgba(23, 77, 53, 0.08); vertical-align: top;">
                    <span style="display: inline-block; background-color: #E9F4EE; color: #174D35; font-size: 12px; font-weight: 700; padding: 4px 12px; border-radius: 6px; border: 1px solid rgba(23, 77, 53, 0.25);">
                      {inquiry.inquiry_type}
                    </span>
                  </td>
                </tr>
                <tr>
                  <td style="padding: 11px 16px; font-size: 13px; font-weight: 600; color: #556B5F; border-bottom: 1px solid rgba(23, 77, 53, 0.08); vertical-align: top;">Submitted On:</td>
                  <td style="padding: 11px 16px; font-size: 13.5px; color: #17231C; border-bottom: 1px solid rgba(23, 77, 53, 0.08); vertical-align: top;">{created_str}</td>
                </tr>
                <tr>
                  <td style="padding: 11px 16px; font-size: 13px; font-weight: 600; color: #556B5F; border-bottom: 1px solid rgba(23, 77, 53, 0.08); vertical-align: top;">Inquiry ID:</td>
                  <td style="padding: 11px 16px; font-size: 13.5px; color: #17231C; font-weight: 600; border-bottom: 1px solid rgba(23, 77, 53, 0.08); vertical-align: top;">#{inquiry.id}</td>
                </tr>
                <tr>
                  <td style="padding: 11px 16px; font-size: 13px; font-weight: 600; color: #556B5F; vertical-align: top;">Client IP:</td>
                  <td style="padding: 11px 16px; font-size: 12px; color: #556B5F; font-family: SFMono-Regular, Menlo, Monaco, Consolas, 'Liberation Mono', monospace; vertical-align: top;">{inquiry.ip_address or 'Unknown'}</td>
                </tr>
              </table>

              <!-- Message Section -->
              <div style="font-size: 12px; font-weight: 700; color: #556B5F; text-transform: uppercase; letter-spacing: 0.06em; margin-bottom: 6px;">
                Message:
              </div>
              <div style="background-color: #FFFFFF; border-left: 4px solid #174D35; border-top: 1px solid rgba(23, 77, 53, 0.12); border-right: 1px solid rgba(23, 77, 53, 0.12); border-bottom: 1px solid rgba(23, 77, 53, 0.12); border-radius: 0 8px 8px 0; padding: 16px 20px; margin-bottom: 26px; font-size: 14.5px; line-height: 1.65; color: #2F3E35;">
                {safe_message}
              </div>

              <!-- CTA Button -->
              <table role="presentation" border="0" cellspacing="0" cellpadding="0" align="center" style="margin: 0 auto;">
                <tr>
                  <td align="center" style="border-radius: 6px; background-color: #174D35;">
                    <a href="mailto:{inquiry.email}?subject=Re:%20Khandelia%20Oils%20Inquiry%20%23{inquiry.id}" style="display: inline-block; background-color: #174D35; color: #FFFFFF !important; font-size: 14px; font-weight: 600; text-decoration: none; padding: 12px 26px; border-radius: 6px; border: 1px solid #113625; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;">
                      &rarr; Reply Directly to {inquiry.full_name}
                    </a>
                  </td>
                </tr>
              </table>
            </td>
          </tr>

          <!-- Corporate Footer -->
          <tr>
            <td align="center" style="background-color: #174D35; background: linear-gradient(135deg, #174D35 0%, #113625 100%); border-top: 3px solid #E9B832; padding: 22px 24px; text-align: center; font-size: 12px; color: #FAF8F5; line-height: 1.6; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;">
              <strong style="color: #FFFFFF; font-size: 13px;">Khandelia Oils Inc.</strong> &bull; <span style="color: #E9B832;">Canadian Oilseed Processing Facility</span><br>
              <span style="color: #E2EBE5;">Alberta, Canada &bull; From Seed to Oil &bull; </span><a href="https://khandelia.ca" style="color: #E9B832; text-decoration: underline; font-weight: 600;">khandelia.ca</a>
              <div style="font-size: 11px; color: #A8C2B3; margin-top: 8px;">
                This is an automated notification dispatched from the Khandelia Oils Inc. official website. Confidential enterprise communication.
              </div>
            </td>
          </tr>

        </table>
      </td>
    </tr>
  </table>
</body>
</html>"""

    @staticmethod
    def _build_user_confirmation_html(inquiry: ContactInquiryDB) -> str:
        """
        Builds the User Confirmation HTML email with Khandelia Oils Inc. corporate branding,
        confirming receipt of their specific inquiry category.
        Strictly inline-CSS styled with constrained 160px logo for email-client safety.
        """
        created_str = (
            inquiry.created_at.strftime("%B %d, %Y at %I:%M %p UTC")
            if inquiry.created_at
            else datetime.now(timezone.utc).strftime("%B %d, %Y at %I:%M %p UTC")
        )
        safe_message = (inquiry.message or "").replace("\n", "<br>")

        return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Inquiry Confirmation — Khandelia Oils Inc.</title>
  <style>
    body {{ margin: 0; padding: 0; background-color: #F5F2E8; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; }}
    table {{ border-collapse: collapse; mso-table-lspace: 0pt; mso-table-rspace: 0pt; }}
    img {{ -ms-interpolation-mode: bicubic; border: 0; outline: none; text-decoration: none; }}
  </style>
</head>
<body style="margin: 0; padding: 0; background-color: #F5F2E8; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; color: #17231C; -webkit-font-smoothing: antialiased;">
  <!-- Full Background Wrapper -->
  <table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="background-color: #F5F2E8; width: 100%; margin: 0; padding: 30px 10px;">
    <tr>
      <td align="center" style="padding: 0;">
        <!-- Centered Fixed-Width 600px Container -->
        <table role="presentation" width="600" border="0" cellspacing="0" cellpadding="0" style="width: 100%; max-width: 600px; margin: 0 auto; background-color: #FFFFFF; border-radius: 12px; overflow: hidden; border: 1px solid rgba(23, 77, 53, 0.15); box-shadow: 0 4px 20px rgba(22, 43, 32, 0.08);">
          
          <!-- Corporate Brand Header -->
          <tr>
            <td align="center" style="background-color: #174D35; background: linear-gradient(135deg, #174D35 0%, #113625 100%); padding: 28px 24px 22px; text-align: center; border-bottom: 4px solid #E9B832;">
              <table role="presentation" border="0" cellspacing="0" cellpadding="0" align="center" style="margin: 0 auto;">
                <tr>
                  <td align="center" style="text-align: center; padding-bottom: 4px;">
                    <div style="font-family: Georgia, 'Times New Roman', serif; font-size: 26px; font-weight: 700; color: #FFFFFF; letter-spacing: 0.04em; text-transform: uppercase; line-height: 1.2;">
                      Khandelia <span style="color: #E9B832;">Oils</span> Inc.
                    </div>
                    <div style="font-size: 11px; font-weight: 700; color: #E9B832; letter-spacing: 0.20em; text-transform: uppercase; margin-top: 5px; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;">
                      From Seed to Oil &bull; Alberta, Canada
                    </div>
                  </td>
                </tr>
                <tr>
                  <td align="center" style="padding-top: 12px; text-align: center;">
                    <span style="display: inline-block; background-color: rgba(233, 184, 50, 0.2); border: 1px solid #E9B832; color: #FAF8F5; font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.08em; padding: 4px 14px; border-radius: 999px; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;">
                      Inquiry Received &bull; Confirmation
                    </span>
                  </td>
                </tr>
              </table>
            </td>
          </tr>

          <!-- Main Body Content -->
          <tr>
            <td style="padding: 30px 32px 26px; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;">
              <div style="font-size: 17px; font-weight: 700; color: #174D35; margin-bottom: 14px;">
                Dear {inquiry.full_name},
              </div>
              
              <!-- Required Exact Confirmation Text -->
              <div style="font-size: 15px; line-height: 1.65; color: #2F3E35; margin-bottom: 22px; background-color: #F8FAF8; border: 1px solid rgba(23, 77, 53, 0.12); border-left: 4px solid #E9B832; padding: 16px 20px; border-radius: 0 8px 8px 0;">
                Thank you for contacting Khandelia Oils Inc. Your inquiry has been successfully received. Our team will review your request and get back to you with an update as soon as possible.
              </div>

              <h3 style="font-size: 13px; text-transform: uppercase; letter-spacing: 0.06em; color: #174D35; margin: 0 0 10px 0; font-weight: 700;">
                Summary of Your Inquiry:
              </h3>

              <!-- Summary Table -->
              <table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="width: 100%; background-color: #FAF8F5; border: 1px solid rgba(23, 77, 53, 0.10); border-radius: 8px; margin-bottom: 22px; border-collapse: collapse;">
                <tr>
                  <td style="padding: 11px 16px; font-size: 13px; font-weight: 600; color: #556B5F; width: 140px; border-bottom: 1px solid rgba(23, 77, 53, 0.08); vertical-align: top;">Reference ID:</td>
                  <td style="padding: 11px 16px; font-size: 14px; color: #17231C; font-weight: 700; border-bottom: 1px solid rgba(23, 77, 53, 0.08); vertical-align: top;">#{inquiry.id}</td>
                </tr>
                <tr>
                  <td style="padding: 11px 16px; font-size: 13px; font-weight: 600; color: #556B5F; border-bottom: 1px solid rgba(23, 77, 53, 0.08); vertical-align: top;">Inquiry Category:</td>
                  <td style="padding: 11px 16px; font-size: 13px; border-bottom: 1px solid rgba(23, 77, 53, 0.08); vertical-align: top;">
                    <span style="display: inline-block; background-color: #E9F4EE; color: #174D35; font-size: 12px; font-weight: 700; padding: 4px 12px; border-radius: 6px; border: 1px solid rgba(23, 77, 53, 0.25);">
                      {inquiry.inquiry_type}
                    </span>
                  </td>
                </tr>
                <tr>
                  <td style="padding: 11px 16px; font-size: 13px; font-weight: 600; color: #556B5F; border-bottom: 1px solid rgba(23, 77, 53, 0.08); vertical-align: top;">Date Received:</td>
                  <td style="padding: 11px 16px; font-size: 13.5px; color: #17231C; border-bottom: 1px solid rgba(23, 77, 53, 0.08); vertical-align: top;">{created_str}</td>
                </tr>
                <tr>
                  <td style="padding: 11px 16px; font-size: 13px; font-weight: 600; color: #556B5F; vertical-align: top;">Your Message:</td>
                  <td style="padding: 11px 16px; font-size: 13.5px; color: #4A5568; vertical-align: top;">
                    <div style="background-color: #FFFFFF; border: 1px solid rgba(23, 77, 53, 0.10); border-radius: 6px; padding: 12px 14px; line-height: 1.6; font-style: italic;">
                      {safe_message}
                    </div>
                  </td>
                </tr>
              </table>

              <!-- Corporate Information Note -->
              <div style="margin-top: 24px; padding-top: 18px; border-top: 1px dashed rgba(23, 77, 53, 0.18); font-size: 13px; color: #4B5950; line-height: 1.6;">
                <strong style="color: #174D35;">About Khandelia Oils Inc.:</strong><br>
                We are dedicated to establishing a modern mechanical canola and oilseed processing facility in Alberta, Canada. If you have additional documents, specifications, or urgent questions, please feel free to reach out directly through our website at <a href="https://khandelia.ca" style="color: #174D35; text-decoration: underline; font-weight: 600;">khandelia.ca</a>.
              </div>
            </td>
          </tr>

          <!-- Corporate Footer -->
          <tr>
            <td align="center" style="background-color: #174D35; background: linear-gradient(135deg, #174D35 0%, #113625 100%); border-top: 3px solid #E9B832; padding: 22px 24px; text-align: center; font-size: 12px; color: #FAF8F5; line-height: 1.6; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;">
              <strong style="color: #FFFFFF; font-size: 13px;">Khandelia Oils Inc.</strong> &bull; <span style="color: #E9B832;">From Seed to Oil</span><br>
              <span style="color: #E2EBE5;">Alberta, Canada &bull; </span><a href="https://khandelia.ca" style="color: #E9B832; text-decoration: underline; font-weight: 600;">khandelia.ca</a>
              <div style="font-size: 11px; color: #A8C2B3; margin-top: 8px;">
                This is an automated confirmation message sent to acknowledge receipt of your website inquiry.
              </div>
            </td>
          </tr>

        </table>
      </td>
    </tr>
  </table>
</body>
</html>"""

    @staticmethod
    def _send_smtp(sender_user: str, sender_pass: str, recipient: str, subject: str, html_body: str, plain_body: str) -> tuple[bool, str]:
        """
        Attempts sending a clean HTML email via specified SMTP credentials with zero attachments.
        Returns (success: bool, error_message: str).
        """
        try:
            msg_root = MIMEMultipart("alternative")
            msg_root["From"] = sender_user
            msg_root["To"] = recipient
            msg_root["Reply-To"] = sender_user
            msg_root["Subject"] = subject
            msg_root["Date"] = email.utils.formatdate(localtime=True)

            # Plain text part
            msg_root.attach(MIMEText(plain_body, "plain", "utf-8"))
            # HTML part
            msg_root.attach(MIMEText(html_body, "html", "utf-8"))

            clean_pwd = sender_pass.replace(" ", "").strip()
            server = smtplib.SMTP(settings.SMTP_HOST, settings.SMTP_PORT, timeout=12)
            server.ehlo()
            server.starttls()
            server.ehlo()
            server.login(sender_user, clean_pwd)
            server.sendmail(sender_user, [recipient], msg_root.as_string())
            server.quit()
            return True, ""
        except Exception as err:
            return False, str(err)

    @classmethod
    def _send_with_failover(cls, recipient: str, subject: str, html_body: str, plain_body: str, email_type_label: str) -> bool:
        """
        Sends an email with automatic dual-account failover:
        Primary: noreplykogm@gmail.com
        Secondary: chd.kogm@gmail.com (on quota exhaustion or error)
        """
        # 1. Primary SMTP Attempt
        primary_user = settings.PRIMARY_SMTP_USER
        primary_pass = settings.PRIMARY_SMTP_PASSWORD
        
        logger.info(f"[{email_type_label}] Dispatching via PRIMARY SMTP ({primary_user}) to {recipient}...")
        success, err = cls._send_smtp(primary_user, primary_pass, recipient, subject, html_body, plain_body)
        
        if success:
            logger.info(f"[{email_type_label} SUCCESS] Delivered via {primary_user} to {recipient}")
            print(f"[{email_type_label} SUCCESS -> {recipient}]: {subject}")
            return True

        # 2. Automatic Failover to Secondary SMTP
        logger.warning(f"[{email_type_label} PRIMARY FAILED: {err}] Falling back to SECONDARY SMTP ({settings.SECONDARY_SMTP_USER})...")
        secondary_user = settings.SECONDARY_SMTP_USER
        secondary_pass = settings.SECONDARY_SMTP_PASSWORD
        
        success_sec, err_sec = cls._send_smtp(secondary_user, secondary_pass, recipient, subject, html_body, plain_body)
        if success_sec:
            logger.info(f"[{email_type_label} FAILOVER SUCCESS] Delivered via {secondary_user} to {recipient}")
            print(f"[{email_type_label} FAILOVER SUCCESS -> {recipient}]: {subject}")
            return True

        logger.error(f"[{email_type_label} FAILED] Both primary ({err}) and secondary ({err_sec}) SMTP accounts failed.")
        print(f"[{email_type_label} CRITICAL DISPATCH FAILURE for {recipient}: {err} | {err_sec}]")
        return False

    @classmethod
    def notify_owner_new_inquiry(cls, inquiry: ContactInquiryDB) -> bool:
        """
        Dispatches notification email to official owner recipient.
        Testing Mode: Sent strictly to OWNER_NOTIFICATION_EMAIL (itchd.kogm@gmail.com).
        IMPORTANT: ryaan@khandelia.ca is NOT emailed during testing mode.
        """
        recipient = getattr(settings, "OWNER_NOTIFICATION_EMAIL", "itchd.kogm@gmail.com")
        subject = f"[Khandelia Oils Inquiry #{inquiry.id}] {inquiry.inquiry_type} - {inquiry.full_name}"
        html_body = cls._build_owner_notification_html(inquiry)
        plain_body = f"""
===========================================================
NEW INQUIRY RECEIVED — KHANDELIA OILS INC.
===========================================================
Inquiry ID: #{inquiry.id}
Date: {inquiry.created_at.strftime('%Y-%m-%d %H:%M:%S UTC') if inquiry.created_at else 'N/A'}
From: {inquiry.full_name} <{inquiry.email}>
Category: {inquiry.inquiry_type}
Client IP: {inquiry.ip_address}
-----------------------------------------------------------
Message:
{inquiry.message}
-----------------------------------------------------------
Recipient: {recipient}
===========================================================
"""
        return cls._send_with_failover(recipient, subject, html_body, plain_body, "OWNER NOTIFICATION")

    @classmethod
    def send_user_confirmation(cls, inquiry: ContactInquiryDB) -> bool:
        """
        Dispatches confirmation email to the user submitting the inquiry.
        Testing Mode: If USE_TEST_CONFIRMATION_EMAIL=True, routes to USER_CONFIRMATION_TEST_EMAIL (khandelia@yopmail.com).
        Production Mode: If USE_TEST_CONFIRMATION_EMAIL=False, routes to inquiry.email.
        """
        if getattr(settings, "USE_TEST_CONFIRMATION_EMAIL", True):
            recipient = getattr(settings, "USER_CONFIRMATION_TEST_EMAIL", "er.shivamwallu@gmail.com")
            logger.info(f"[TESTING MODE] Routing confirmation email to test mailbox: {recipient}")
        else:
            recipient = inquiry.email

        subject = f"Inquiry Received: {inquiry.inquiry_type} - Khandelia Oils Inc."
        html_body = cls._build_user_confirmation_html(inquiry)
        plain_body = f"""
Dear {inquiry.full_name},

Thank you for contacting Khandelia Oils Inc. Your inquiry has been successfully received. Our team will review your request and get back to you with an update as soon as possible.

Summary of Your Inquiry:
- Reference ID: #{inquiry.id}
- Category: {inquiry.inquiry_type}
- Date Received: {inquiry.created_at.strftime('%Y-%m-%d %H:%M:%S UTC') if inquiry.created_at else 'N/A'}

Your Message:
{inquiry.message}

Khandelia Oils Inc. — From Seed to Oil
Alberta, Canada • https://khandelia.ca
"""
        return cls._send_with_failover(recipient, subject, html_body, plain_body, "USER CONFIRMATION")

    @classmethod
    def notify_new_inquiry(cls, inquiry: ContactInquiryDB) -> bool:
        """Dispatches both owner notification and user confirmation."""
        res_owner = cls.notify_owner_new_inquiry(inquiry)
        res_user = cls.send_user_confirmation(inquiry)
        return res_owner or res_user
