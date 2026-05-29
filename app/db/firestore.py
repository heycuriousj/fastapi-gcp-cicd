import firebase_admin

from firebase_admin import (
    credentials,
    firestore
)

from app.core.config import (
    FIREBASE_CREDENTIALS
)

db = None

if FIREBASE_CREDENTIALS:

    cred = credentials.Certificate(
        FIREBASE_CREDENTIALS
    )

    firebase_admin.initialize_app(cred)

    db = firestore.client()