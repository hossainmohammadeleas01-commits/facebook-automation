"""
Content Generator Module
Generates post text and video scripts based on trending topics.
"""
import logging
import random
from datetime import datetime

class ContentGenerator:
    def __init__(self):
        self.templates = {
            "hook": [
                "আপনি কি জানেন {topic} সম্পর্কে এই রহস্যটি?",
                "এই নEW প্রমিত সম্পর্কে অবহিত থাকুন: {topic}",
                "কেউ বলবে না আপনাকে {topic} সম্পর্কে!"
            ],
            "body": [
                "আজকের পোস্টে আমরা আলোচনা করব {topic} এর বাস্তব óptিকতা।",
                "{topic} আপনার দৈনন্দিন জীবনকে কীভাবে পরিবর্তন করতে পারে, জানুন এখানে।",
                "যদি আপনি {topic} সম্পর্কে জানতে চান, তাহলে এই ভিডিওটি আপনার জন্য।"
            ],
            "cta": [
                "লাইক, শেয়ার এবং সাবস্ক্রাইব করুন المزيد পাওয়ার জন্য।",
                "কমেন্টে আপনার মতামত আমাদের জানান!",
                "এই পোস্টটি বন্ধুদের সাথে শেয়ার করুন যাতে তারাও উপকৃত হতে পারে।"
            ]
        }
        logging.info("Content Generator initialized")

    def generate_script(self, trends):
        """
        Generate a complete content script based on trending topics.
        Returns a dictionary with title, description, hashtags, and video_script.
        """
        if not trends:
            return self._get_default_script()

        # Pick the top trend
        top_trend = trends[0]
        topic = top_trend.get('topic', 'Trending Topic')
        source = top_trend.get('source', 'social media')

        # Generate post content
        title = f"ট্রেন্ডিং: {topic}"

        description = self._generate_post_body(topic)
        hashtags = self._generate_hashtags(topic)
        video_script = self._generate_video_script(topic, source)

        script = {
            "title": title,
            "description": description,
            "hashtags": " ".join(hashtags),
            "video_script": video_script,
            "topic": topic,
            "source": source,
            "created_at": str(datetime.now())
        }

        logging.info(f"Generated content for topic: {topic}")
        return script

    def _generate_post_body(self, topic):
        """Generate the main post text"""
        body_templates = [
            f"আজকের trataba টপিক হলো: {topic}। এটি বর্তমানে সোশাল মিডিয়ায় ছড়িয়ে পড়ছে।\n\nএই ভিডিওতে আমরা দেখাব কীভাবে আপনি এই ট্রেন্ডটি ব্যবহার করতে পারেন।\n\nথamycinে থাকুন এবং আমাদের পেজ ফলো করুন আরো আপডেটের জন্য।",
            f"{topic} সম্পর্কে সবার আগ্রহ বাড়ছে। কেন এই টপিকটি এতো ভাইরাল হচ্ছে? গো এবং জেনে নিন!\n\nআমাদের রেগুলার কন্টেন্ট মিস করতে না চাইলে এখনই ফলো করুন।",
            f"যsmarty都知道, {topic} এখন সবার কথার_center। আমরা এই ট্রেন্ডটি গভীরভাবে বিশ্লেষণ করেছি।\n\nবিস্তারিত জানতে ভিডিওটি দেখুন এবং আমাদের সাথে যুক্ত থাকুন।"
        ]
        return random.choice(body_templates)

    def _generate_hashtags(self, topic):
        """Generate relevant hashtags"""
        base_hashtags = ["#Trending", "#Viral", "#Facebook", "#Bangladesh", "#SocialMedia"]
        topic_hashtags = [f"#{topic.replace(' ', '')}"]
        return base_hashtags + topic_hashtags[:2]

    def _generate_video_script(self, topic, source):
        """Generate video script for Reel"""
        script = f"""
ভিডিও স্ক্রিপ্ট - {topic}
সময়কাল: ১৫-৩০ সেকেন্ড (Reels)

[শুরু - ৩ সেকেন্ড]
হুক: "কি আপনি {topic} সম্পর্কে জেনে চান?"

[মध्यে - ১৫ সেকেন্ড]
এখানে এই ট্রেন্ডের মূল পয়েন্টগুলো বিস্তারিত আলোচনা করা হবে।
কীভাবে এটি ব্যবহার করবেন, কোথা থেকে শুরু করবেন - সবকিছু সহজভাবে ব্যাখ্যা করা হবে।

[শেষ - ১২ সেকেন্ড]
কল-টু-অ্যাকশন: "লাইক, শেয়ার এবং ফলো করুন আরো টিপস পাওয়ার জন্য। কমেন্টে আমাদের জানুন আপনার মতামত।"
"""
        return script.strip()

    def _get_default_script(self):
        """Default script when no trends found"""
        return {
            "title": "দৈনন্দিন টিপস",
            "description": "আজকের জন্য কিছু উপযোগী টিপস। আমাদের পেজে থাকুন আরো আপডেটের জন্য।",
            "hashtags": "#Trending #Viral #Facebook #Tips #Lifestyle",
            "video_script": "ডিফল্ট রেল স্ক্রিপ্ট - ব্যবহারকারী সম্পৃক্ততায় অনুযায়ী পরিবর্তন করুন।",
            "topic": "General",
            "source": "default",
            "created_at": str(datetime.now())
        }