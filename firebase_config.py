import streamlit as st
import firebase_admin
from firebase_admin import credentials, firestore

try:
    firebase_secrets = dict(st.secrets["firebase_service_account"])

    if not firebase_admin._apps:
        cred = credentials.Certificate(firebase_secrets)
        firebase_admin.initialize_app(cred)
        print("✅ Firebase initialized successfully.")

    db = firestore.client()
    print("✅ Firestore connected successfully.")

except Exception as e:
    st.error(f"Firebase Error: {e}")
    print("❌ Firebase Error:", e)
    raise