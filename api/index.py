"""Vercel serverless entry point for the Flask application."""
from chatbot import app

# Vercel detects this WSGI application and serves the Flask routes.
