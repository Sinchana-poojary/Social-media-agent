# utils/generator.py
import json
import os
from groq import Groq
from .prompts import CAMPAIGN_PROMPT

class SocialMediaGenerator:
    def __init__(self, api_key: str, model: str = "llama3-8b-8192"):
        self.client = Groq(api_key=api_key)
        self.model = model

    def _call_llm(self, prompt: str):
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are a creative social media content generator."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.9,
            max_tokens=1800
        )
        return response.choices[0].message.content

    def _extract_json(self, text: str):
        start = text.find("[")
        end = text.rfind("]")
        if start != -1 and end != -1:
            return text[start:end+1]
        return text

    def _fix_json(self, raw):
        fix_prompt = "Convert the following into a STRICT valid JSON array. Return ONLY JSON:\n" + raw
        fixed = self._call_llm(fix_prompt)
        json_part = self._extract_json(fixed)
        return json.loads(json_part)

    def generate_campaign(self, brand, platform, tone, audience, campaign_goal, num_posts=5, include_image_prompts=True):

        # Replace placeholders safely
        prompt = (
            CAMPAIGN_PROMPT
            .replace("%%N%%", str(num_posts))
            .replace("%%PLATFORM%%", platform)
            .replace("%%BRAND%%", brand)
            .replace("%%TONE%%", tone)
            .replace("%%AUDIENCE%%", audience)
            .replace("%%GOAL%%", campaign_goal)
        )

        raw = self._call_llm(prompt)

        # Try to extract JSON
        json_text = self._extract_json(raw)

        try:
            posts = json.loads(json_text)
        except:
            posts = self._fix_json(raw)

        # Normalize hashtags & missing fields
        cleaned_posts = []
        for p in posts:
            cleaned_posts.append({
                "idea_title": p.get("idea_title", "Untitled"),
                "idea_description": p.get("idea_description", ""),
                "caption_short": p.get("caption_short", ""),
                "caption_long": p.get("caption_long", ""),
                "cta": p.get("cta", ""),
                "hashtags": p.get("hashtags", []),
                "image_prompt": p.get("image_prompt", "") if include_image_prompts else ""
            })

        return {"posts": cleaned_posts}
