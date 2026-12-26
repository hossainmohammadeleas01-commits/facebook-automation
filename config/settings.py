"""
Configuration Settings for Facebook Automation App
"""
import os

# Facebook API Configuration
FACEBOOK_PAGE_ID = os.getenv('FACEBOOK_PAGE_ID', 'YOUR_PAGE_ID_HERE')
FACEBOOK_ACCESS_TOKEN = os.getenv('FACEBOOK_ACCESS_TOKEN', 'YOUR_ACCESS_TOKEN_HERE')

# Scheduling Configuration
POST_TIME = "09:00"  # Daily post time in 24-hour format
TIMEZONE = "Asia/Dhaka"

# Content Configuration
MAX_TRENDS_PER_DAY = 3
DEFAULT_LANGUAGE = "bn"  # Bengali

# Video Configuration
VIDEO_WIDTH = 1080
VIDEO_HEIGHT = 1920  # Vertical for Reels
VIDEO_FPS = 24
VIDEO_DURATION = 15  # seconds

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_DIR = os.path.join(BASE_DIR, 'assets')
DATA_DIR = os.path.join(BASE_DIR, 'data')
LOGS_DIR = os.path.join(BASE_DIR, 'logs')