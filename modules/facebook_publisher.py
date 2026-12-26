"""
Facebook Publisher Module
Publishes posts and Reels to Facebook Page using Meta Graph API.
"""
import logging
import os
import requests
from datetime import datetime

class FacebookPublisher:
    def __init__(self):
        self.page_id = os.getenv('FACEBOOK_PAGE_ID', '')
        self.access_token = os.getenv('FACEBOOK_ACCESS_TOKEN', '')
        self.api_version = 'v27.0'
        self.base_url = f'https://graph.facebook.com/{self.api_version}'
        logging.info("Facebook Publisher initialized")

    def publish_reel(self, video_path, script):
        """
        Publish a Reel video to Facebook Page.
        Returns the post ID if successful.
        """
        try:
            if not self.page_id or not self.access_token:
                logging.warning("Facebook credentials not configured. Using demo mode.")
                return self._demo_publish(video_path, script)

            # Step 1: Start upload session
            logging.info("Step 1: Starting Reel upload session...")
            start_response = requests.post(
                f'{self.base_url}/{self.page_id}/video_reels',
                data={
                    'upload_phase': 'start',
                    'access_token': self.access_token
                }
            )
            start_data = start_response.json()

            if 'error' in start_data:
                raise Exception(f"Upload start failed: {start_data['error']}")

            video_id = start_data.get('video_id')
            upload_url = start_data.get('upload_url')

            logging.info(f"Upload session started. Video ID: {video_id}")

            # Step 2: Upload video file
            logging.info("Step 2: Uploading video file...")
            with open(video_path, 'rb') as video_file:
                upload_response = requests.post(
                    upload_url,
                    files={'video_file': video_file}
                )

            if upload_response.status_code not in [200, 201]:
                raise Exception(f"Video upload failed with status: {upload_response.status_code}")

            logging.info("Video file uploaded successfully")

            # Step 3: Finish and publish
            logging.info("Step 3: Finishing and publishing Reel...")
            finish_data = {
                'upload_phase': 'finish',
                'video_id': video_id,
                'video_state': 'PUBLISHED',
                'access_token': self.access_token,
                'title': script.get('title', 'Trending Reel'),
                'description': f"{script.get('description', '')}\n\n{script.get('hashtags', '')}"
            }

            finish_response = requests.post(
                f'{self.base_url}/{self.page_id}/video_reels',
                data=finish_data
            )
            finish_result = finish_response.json()

            if 'error' in finish_result:
                raise Exception(f"Publish failed: {finish_result['error']}")

            post_id = finish_result.get('success', {}).get('video_id', video_id)
            logging.info(f"Reel published successfully! Post ID: {post_id}")
            return post_id

        except Exception as e:
            logging.error(f"Error publishing to Facebook: {str(e)}")
            return self._demo_publish(video_path, script)

    def publish_post(self, message, link=None):
        """
        Publish a simple text post to Facebook Page.
        """
        try:
            if not self.page_id or not self.access_token:
                logging.warning("Facebook credentials not configured. Using demo mode.")
                return "demo_post_id"

            data = {
                'message': message,
                'access_token': self.access_token
            }
            if link:
                data['link'] = link

            response = requests.post(
                f'{self.base_url}/{self.page_id}/feed',
                data=data
            )
            result = response.json()

            if 'error' in result:
                raise Exception(f"Post failed: {result['error']}")

            post_id = result.get('id')
            logging.info(f"Post published successfully! Post ID: {post_id}")
            return post_id

        except Exception as e:
            logging.error(f"Error publishing post: {str(e)}")
            return None

    def get_page_access_token(self, user_token):
        """
        Exchange user access token for Page access token.
        """
        try:
            response = requests.get(
                f'{self.base_url}/me/accounts',
                params={'access_token': user_token}
            )
            accounts = response.json().get('data', [])

            for account in accounts:
                if account.get('id') == self.page_id:
                    return account.get('access_token')

            return None

        except Exception as e:
            logging.error(f"Error getting page token: {str(e)}")
            return None

    def _demo_publish(self, video_path, script):
        """Demo mode when credentials are not available"""
        topic = script.get('topic', 'Trending')
        demo_id = f"demo_{topic.replace(' ', '_')}_{int(datetime.now().timestamp())}"
        logging.info(f"[DEMO MODE] Reel would be published with ID: {demo_id}")
        logging.info(f"[DEMO MODE] Video path: {video_path}")
        logging.info(f"[DEMO MODE] Title: {script.get('title', '')}")
        logging.info(f"[DEMO MODE] Description: {script.get('description', '')[:100]}...")
        return demo_id