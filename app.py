import streamlit as st
from utils.generator import SocialMediaGenerator
from dotenv import load_dotenv
import os
import pandas as pd

# Load environment variables (.env)
load_dotenv()

OPENAI_KEY = os.getenv("OPENAI_API_KEY")
MODEL = os.getenv("MODEL", "gpt-3.5-turbo")

# --- Page Setup ---
st.set_page_config(page_title="Social Media Agent", layout="wide")

st.markdown("""
<style>
.main > div {padding: 1rem 2rem;}
.stApp { background-color: #fafafa; }
.card { background: white; border-radius:12px; padding:18px; box-shadow: 0 4px 18px rgba(0,0,0,0.06); }
.muted { color: #6b7280; }
.left-col { max-width: 320px; }
</style>
""", unsafe_allow_html=True)

# --- Layout ---
left, right = st.columns([1, 3])

# LEFT SECTION
with left:
    st.markdown('<div class="card left-col">', unsafe_allow_html=True)
    st.markdown("## 🛈 How to Use This App")
    st.markdown("1. Enter brand details.\n2. Select platform & tone.\n3. Choose number of posts.\n4. Click Generate.\n")
    st.markdown("---")
    st.markdown("**Note:** Add your `OPENAI_API_KEY` in a `.env` file.")
    st.markdown("</div>", unsafe_allow_html=True)

# RIGHT SECTION
with right:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("## ✨ Social Media Agent (Minimal UI)")
    st.markdown('<p class="muted">Generate ideas, captions, hashtags & export CSV</p>', unsafe_allow_html=True)

    st.markdown("### Step 1 — Brand & Audience")
    brand = st.text_input("Brand Name", "Your Brand")
    audience = st.text_area("Target Audience", "Young adults interested in fitness", height=60)

    st.markdown("### Step 2 — Platform & Tone")
    platform = st.selectbox("Platform", ["Instagram", "Facebook", "X (Twitter)", "LinkedIn", "Pinterest", "YouTube Short"])
    tone = st.selectbox("Tone", ["Friendly", "Professional", "Humorous", "Inspiring"])

    st.markdown("### Step 3 — Number of Posts")
    num_posts = st.slider("Select number of ideas", 1, 14, 5)

    include_image_prompts = st.checkbox("Include Image Prompts", value=False)

    generate_button = st.button("🚀 Generate Content")
    st.markdown("</div>", unsafe_allow_html=True)

# --- GENERATION LOGIC ---
if generate_button:
    if not OPENAI_KEY:
        st.error("No OPENAI_API_KEY found. Add it to your .env file!")
    else:
        st.info("Generating content... Please wait.")

        generator = SocialMediaGenerator(api_key=OPENAI_KEY, model=MODEL)

        results = generator.generate_campaign(
            brand=brand,
            platform=platform,
            tone=tone,
            audience=audience,
            campaign_goal="general engagement",
            num_posts=num_posts,
            include_image_prompts=include_image_prompts
        )

        posts = results["posts"]

        st.success(f"Generated {len(posts)} posts!")

        rows = []

        for i, p in enumerate(posts, start=1):
            st.markdown(f"### {i}. {p['idea_title']}")
            st.write(p["idea_description"])

            st.markdown("**Short Caption**")
            st.write(p["caption_short"])

            st.markdown("**Long Caption**")
            st.write(p["caption_long"])

            st.write("**CTA:** " + p["cta"])

            tags = ", ".join(p["hashtags"])
            st.write("**Hashtags:** " + tags)

            if include_image_prompts:
                st.write("**Image Prompt:** " + p["image_prompt"])

            st.write("---")

            rows.append({
                "Title": p["idea_title"],
                "Description": p["idea_description"],
                "Short Caption": p["caption_short"],
                "Long Caption": p["caption_long"],
                "CTA": p["cta"],
                "Hashtags": tags,
                "Image Prompt": p.get("image_prompt", "")
            })

        df = pd.DataFrame(rows)
        st.markdown("### Download CSV")
        csv = df.to_csv(index=False).encode()
        st.download_button("Download CSV", csv, "social_campaign.csv", "text/csv")
