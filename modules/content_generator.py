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
                "আপনি কি {topic} সম্পর্কে এই রহস্যটি জানেন?",
                "এই নতুন ট্রেন্ডটি সম্পর্কে জেনে নিন: {topic}",
                "কেউ বলবে না আপনাকে {topic} এর আসল সত্য!"
            ],
            "body": [
                "আজকের পোস্টে আমরা আলোচনা করব {topic} এর বাস্তব সম্ভাবনা নিয়ে।",
                "{topic} আপনার দৈনন্দিন জীবনকে কীভাবে পরিবর্তন করতে পারে, জানুন বিস্তারিত।",
                "যদি আপনি {topic} সম্পর্কে বিস্তারিত জানতে চান, তবে এই ভিডিওটি আপনার জন্য।"
            ],
            "cta": [
                "লাইক, শেয়ার এবং সাবস্ক্রাইব করুন আরও নতুন সব আপডেটের জন্য।",
                "আপনার মতামত আমাদের কমেন্টে জানান!",
                "এই পোস্টটি বন্ধুদের সাথে শেয়ার করুন যাতে তারাও উপকৃত হতে পারে।"
            ]
        }
        logging.info("Content Generator initialized")

    def generate_script(self, trends):
        if not trends:
            return self._get_default_script()

        top_trend = trends[0]
        topic = top_trend.get('topic', 'Trending Topic')
        source = top_trend.get('source', 'social media')

        title = f"ট্রেন্ডিং: {topic}"
        description = self._generate_post_body(topic)
        hashtags = self._generate_hashtags(topic)
        video_script = self._generate_video_script(topic, source)

        return {
            "title": title,
            "description": description,
            "hashtags": " ".join(hashtags),
            "video_script": video_script,
            "topic": topic,
            "source": source,
            "created_at": str(datetime.now())
        }

    def _generate_post_body(self, topic):
        body_templates = [
            f"আজকের ভাইরাল টপিক হলো: {topic}। এটি বর্তমানে সোশাল মিডিয়ায় দারুণ সাড়া ফেলেছে।\n\nএই ভিডিওতে আমরা দেখাব কীভাবে আপনি এই ট্রেন্ডটি ব্যবহার করতে পারেন।\n\nআমাদের পেজ ফলো করে সাথেই থাকুন।",
            f"{topic} সম্পর্কে সবার আগ্রহ বাড়ছে। কেন এই টপিকটি এতো ভাইরাল হচ্ছে? জেনে নিন এখনই!\n\nআমাদের রেগুলার কন্টেন্ট মিস করতে না চাইলে এখনই ফলো করুন।",
            f"বর্তমানে {topic} এখন আলোচনার কেন্দ্রবিন্দুতে। আমরা এই ট্রেন্ডটি গভীরভাবে বিশ্লেষণ করেছি।\n\nবিস্তারিত জানতে ভিডিওটি দেখুন এবং আমাদের সাথে যুক্ত থাকুন।"
        ]
        return random.choice(body_templates)

    def _generate_hashtags(self, topic):
        base_hashtags = ["#Trending", "#Viral", "#Facebook", "#Bangladesh", "#SocialMedia"]
        # বাংলায় হ্যাশট্যাগ ব্যবহার করলে ফেসবুক অ্যালগরিদমে ভালো কাজ করে
        topic_hashtags = [f"#{topic.replace(' ', '')}"]
        return base_hashtags + topic_hashtags[:2]

    def _generate_video_script(self, topic, source):
        return f"""
ভিডিও স্ক্রিপ্ট - {topic}
সময়কাল: ১৫-৩০ সেকেন্ড

[শুরু - ৩ সেকেন্ড]
"আপনি কি {topic} সম্পর্কে জানেন?"

[মধ্য - ১৫ সেকেন্ড]
এখানে এই ট্রেন্ডের মূল পয়েন্টগুলো আলোচনা করা হবে।
কীভাবে এটি ব্যবহার করবেন, কোথা থেকে শুরু করবেন - সবকিছু খুব সহজভাবে ব্যাখ্যা করা হবে।

[শেষ - ১২ সেকেন্ড]
"লাইক, শেয়ার এবং ফলো করুন আরও টিপস পাওয়ার জন্য। কমেন্টে আমাদের জানান আপনার মতামত।"
"""
