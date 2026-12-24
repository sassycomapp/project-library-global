#!/usr/bin/env python3
"""Mybizz test suite: local stand-in for the Amazon SES API (v2 SendEmail).

tools/ts_local.sh starts it beside the mail catcher and points the AWS SDK of
the local runtime at it (AWS_ENDPOINT_URL_SESV2), so an email the application
sends through the SES API lands in the mail catcher's folder (test IN-09).
It listens on this machine only and sends nothing anywhere.

Usage (WSL):
    python3 ses_standin.py PORT MAILDIR
"""
from __future__ import annotations

import base64
import json
import mailbox
import sys
import uuid
from email import message_from_bytes
from email.message import EmailMessage
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

MAILDIR = ""


def to_message(data: dict):
    """The email a SendEmail request describes."""
    content = data.get("Content") or {}
    destination = data.get("Destination") or {}
    if "Raw" in content:
        message = message_from_bytes(base64.b64decode(content["Raw"]["Data"]))
    else:
        simple = content["Simple"]
        message = EmailMessage()
        message["Subject"] = simple["Subject"]["Data"]
        body = simple.get("Body") or {}
        message.set_content((body.get("Text") or {}).get("Data", ""))
        if "Html" in body:
            message.add_alternative(body["Html"]["Data"], subtype="html")
        for header in simple.get("Headers") or []:
            message[header["Name"]] = header["Value"]
    if "From" not in message and data.get("FromEmailAddress"):
        message["From"] = data["FromEmailAddress"]
    for header, key in (("To", "ToAddresses"), ("Cc", "CcAddresses")):
        if header not in message and destination.get(key):
            message[header] = ", ".join(destination[key])
    return message


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path.split("?")[0] != "/v2/email/outbound-emails":
            self.reply(404, {"message": "only SendEmail is stood in for"})
            return
        try:
            data = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))))
            mailbox.Maildir(MAILDIR, create=True).add(to_message(data))
        except (ValueError, KeyError, TypeError) as error:
            self.reply(400, {"message": f"{type(error).__name__}: {error}"})
            return
        self.reply(200, {"MessageId": uuid.uuid4().hex})

    def reply(self, status: int, body: dict):
        out = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(out)))
        self.end_headers()
        self.wfile.write(out)

    def log_message(self, *args):  # addresses and content stay out of the log
        pass


if __name__ == "__main__":
    MAILDIR = sys.argv[2]
    ThreadingHTTPServer(("127.0.0.1", int(sys.argv[1])), Handler).serve_forever()
