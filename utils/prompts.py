# utils/prompts.py
# Safe prompt template using %%PLACEHOLDERS%% (no .format() used)

CAMPAIGN_PROMPT = """
You are a creative social media writer. Create %%N%% post ideas for a %%PLATFORM%% account named "%%BRAND%%".
Tone: %%TONE%%
Target audience: %%AUDIENCE%%
Campaign goal: %%GOAL%%

For each idea provide:
- idea_title (5 words max)
- idea_description (1-2 sentences)
- caption_short (<= 150 chars)
- caption_long (detailed caption up to 200 words)
- cta (1-line call to action)
- hashtags (6-10 items, return as JSON array)
- image_prompt (short DALL·E / Midjourney style prompt)

Return ONLY a strict JSON array, structured like this:
[
  {
    "idea_title": "Sample Title",
    "idea_description": "A short description...",
    "caption_short": "Short caption",
    "caption_long": "Long caption text...",
    "cta": "Call to action",
    "hashtags": ["#tag1", "#tag2"],
    "image_prompt": "A creative prompt here"
  }
]
"""
