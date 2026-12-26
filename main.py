"""
Facebook Automation App - Main Application
Entry point for the automation system.
"""
import os
import sys
import time
import schedule
import logging
from datetime import datetime

# Add modules to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'modules'))

from trend_analyzer import TrendAnalyzer
from content_generator import ContentGenerator
from video_maker import VideoMaker
from facebook_publisher import FacebookPublisher

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/automation.log'),
        logging.StreamHandler()
    ]
)

class FacebookAutomation:
    def __init__(self):
        self.trend_analyzer = TrendAnalyzer()
        self.content_generator = ContentGenerator()
        self.video_maker = VideoMaker()
        self.publisher = FacebookPublisher()

    def run_daily_task(self):
        """Main daily task - runs every day"""
        try:
            logging.info("Starting daily Facebook automation task...")

            # Step 1: Analyze viral trends
            logging.info("Step 1: Analyzing viral trends...")
            trends = self.trend_analyzer.get_daily_trends()
            logging.info(f"Found {len(trends)} trending topics")

            # Step 2: Generate content script
            logging.info("Step 2: Generating content script...")
            script = self.content_generator.generate_script(trends)

            # Step 3: Create Reel video
            logging.info("Step 3: Creating Reel video...")
            video_path = self.video_maker.create_reel(script)

            # Step 4: Publish to Facebook
            logging.info("Step 4: Publishing to Facebook...")
            post_id = self.publisher.publish_reel(video_path, script)

            logging.info(f"Successfully completed daily task! Post ID: {post_id}")

        except Exception as e:
            logging.error(f"Error in daily task: {str(e)}")

    def start_scheduler(self):
        """Start the daily scheduler"""
        # Schedule for 9:00 AM every day
        schedule.every().day.at("09:00").do(self.run_daily_task)

        logging.info("Scheduler started. Waiting for scheduled time...")

        while True:
            schedule.run_pending()
            time.sleep(60)

if __name__ == "__main__":
    app = FacebookAutomation()
    app.run_daily_task()  # Run once immediately for testing