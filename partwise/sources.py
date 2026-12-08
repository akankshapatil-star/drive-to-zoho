"""Google sign-in for the copy scripts.

Reads three GitHub secrets (passed in as environment variables by the workflow):
  GOOGLE_OAUTH_CLIENT_ID, GOOGLE_OAUTH_CLIENT_SECRET, GOOGLE_OAUTH_REFRESH_TOKEN
and returns a requests-style session that adds the Google token to every call and
renews it by itself when it runs out (every hour), so long copies keep working."""
import os

from google.auth.transport.requests import AuthorizedSession
from google.oauth2.credentials import Credentials


def google_session():
    creds = Credentials(
        token=None,
        refresh_token=os.environ["GOOGLE_OAUTH_REFRESH_TOKEN"].strip(),
        client_id=os.environ["GOOGLE_OAUTH_CLIENT_ID"].strip(),
        client_secret=os.environ["GOOGLE_OAUTH_CLIENT_SECRET"].strip(),
        token_uri="https://oauth2.googleapis.com/token",
    )
    return AuthorizedSession(creds)
