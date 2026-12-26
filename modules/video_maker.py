"""
Video Maker Module
Creates Reel videos from generated scripts using MoviePy.
"""
import logging
import os

class VideoMaker:
    def __init__(self):
        self.assets_dir = os.path.join(os.path.dirname(__file__), '..', 'assets')
        self.output_dir = os.path.join(os.path.dirname(__file__), '..', 'data')
        self.ensure_directories()
        logging.info("Video Maker initialized")

    def ensure_directories(self):
        """Ensure required directories exist"""
        os.makedirs(self.assets_dir, exist_ok=True)
        os.makedirs(self.output_dir, exist_ok=True)

    def create_reel(self, script):
        """
        Create a Reel video from the script.
        Returns the path to the created video file.
        """
        try:
            topic = script.get('topic', 'Trending')
            video_script = script.get('video_script', '')
            output_filename = f"reel_{topic.replace(' ', '_')}.mp4"
            output_path = os.path.join(self.output_dir, output_filename)

            logging.info(f"Creating Reel video: {output_filename}")

            # Check if MoviePy is available
            try:
                from moviepy.editor import (TextClip, ColorClip, CompositeVideoClip,
                                              concatenate_videoclips, AudioFileClip)

                # Create a simple vertical video (9:16 aspect ratio for Reels)
                width, height = 1080, 1920
                duration = 15  # seconds

                # Background color
                bg_clip = ColorClip(size=(width, height), color=(20, 30, 48), duration=duration)

                # Text clip with the topic
                text_clip = TextClip(
                    topic,
                    fontsize=70,
                    color='white',
                    font='Arial-Bold',
                    size=(width - 100, None),
                    method='caption'
                )
                text_clip = text_clip.set_position('center').set_duration(duration)

                # Composite the video
                final_clip = CompositeVideoClip([bg_clip, text_clip])
                final_clip = final_clip.set_duration(duration)

                # Write the video file
                final_clip.write_videofile(
                    output_path,
                    fps=24,
                    codec='libx264',
                    audio=False,
                    verbose=False,
                    logger=None
                )

                logging.info(f"Video created successfully: {output_path}")
                return output_path

            except ImportError:
                logging.warning("MoviePy not installed. Creating placeholder video info file instead.")
                # Create a placeholder info file when MoviePy is not available
                info_path = output_path.replace('.mp4', '.txt')
                with open(info_path, 'w', encoding='utf-8') as f:
                    f.write(f"Reel Video Placeholder\n")
                    f.write(f"Topic: {topic}\n")
                    f.write(f"Script:\n{video_script}\n")
                    f.write(f"To create actual videos, install moviepy: pip install moviepy\n")
                logging.info(f"Placeholder info file created: {info_path}")
                return info_path

        except Exception as e:
            logging.error(f"Error creating video: {str(e)}")
            return None