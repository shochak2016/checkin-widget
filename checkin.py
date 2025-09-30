import os
import re
import json
import time
import base64
import sqlite3
import threading
import datetime as dt
from pathlib import Path
from typing import Optional, List
from dateutil import parser as dateparser

# Flask + scheduler
from flask import Flask, request, jsonify
from apscheduler.schedulers.background import BackgroundScheduler

# Google OAuth / Gmail
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# Playwright
from playwright.sync_api import sync_playwright, TimeoutError as PWTimeoutError