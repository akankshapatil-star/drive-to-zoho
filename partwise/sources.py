"""Google sign-in for the copy scripts.

Reads three GitHub secrets (passed in as environment variables by the workflow):
  GOOGLE_OAUTH_CLIENT_ID, GOOGLE_OAUTH_CLIENT_SECRET, GOOGLE_OAUTH_REFRESH_TOKEN
and returns a requests-style session that adds the Google token to every call and
renews it by itself when it runs out. Spaces and quotes pasted around a value are
removed, and a short check line (never the values) is printed to help find a bad secret."""
import os

from google.auth.transport.requests import AuthorizedSession
from google.oauth2.credentials import Credentials


def _env(key):
    return os.environ.get(key, "").strip().strip('"').strip("'").strip()


def google_session():
    rt, cid, cs = _env("GOOGLE_OAUTH_REFRESH_TOKEN"), _env("GOOGLE_OAUTH_CLIENT_ID"), _env("GOOGLE_OAUTH_CLIENT_SECRET")
    print(f"check: refresh token starts {rt[:4]!r}, {len(rt)} characters | "
          f"client id ends right: {cid.endswith('.apps.googleusercontent.com')}, {len(cid)} characters | "
          f"client secret starts {cs[:7]!r}, {len(cs)} characters", flush=True)
    creds = Credentials(token=None, refresh_token=rt, client_id=cid, client_secret=cs,
                        token_uri="https://oauth2.googleapis.com/token")
    return AuthorizedSession(creds)
