import io
import os
import base64
import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
from PIL import Image, ImageDraw

st.set_page_config(
    page_title="Linear Algebra Project — Laptop Recommender & Matrix Lab",
    page_icon="📐",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==============================================================================
# AVATAR & PHOTO LOADER (AUTO-LOADS member1/2/3 FILES FROM GITHUB IF UPLOADED)
# ==============================================================================
def make_default_avatar(bg_hex, hair_hex, shirt_hex, accent_hex):
    svg = f"""
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">
        <defs>
            <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
                <stop offset="0%" stop-color="{bg_hex}"/>
                <stop offset="100%" stop-color="{accent_hex}"/>
            </linearGradient>
        </defs>
        <rect width="200" height="200" rx="100" fill="url(#g)"/>
        <circle cx="100" cy="78" r="36" fill="#FDE6D8"/>
        <path d="M64 74 C64 42, 136 42, 136 74 C132 56, 68 56, 64 74 Z" fill="{hair_hex}"/>
        <circle cx="88" cy="78" r="3.5" fill="#1E293B"/>
        <circle cx="112" cy="78" r="3.5" fill="#1E293B"/>
        <path d="M92 91 Q100 97 108 91" stroke="#C26D53" stroke-width="3" fill="none" stroke-linecap="round"/>
        <path d="M42 185 C46 138, 154 138, 158 185 Z" fill="{shirt_hex}"/>
    </svg>
    """.strip()
    b64 = base64.b64encode(svg.encode("utf-8")).decode("utf-8")
    return f"data:image/svg+xml;base64,{b64}"

def load_member_photo(base_name, fallback_uri):
    for ext in ["jpg", "jpeg", "png", "webp", "JPG", "JPEG", "PNG"]:
        filename = f"{base_name}.{ext}"
        if os.path.exists(filename):
            with open(filename, "rb") as f:
                raw = f.read()
            mime = "image/jpeg" if ext.lower() in ["jpg", "jpeg"] else f"image/{ext.lower()}"
            b64 = base64.b64encode(raw).decode("utf-8")
            return f"data:{mime};base64,{b64}"
    return fallback_uri

DEFAULT_AVATARS = [
    load_member_photo("member1", make_default_avatar("#DBEAFE", "#1E3A8A", "#2563EB", "#BFDBFE")),
    load_member_photo("member2", make_default_avatar("#CCFBF1", "#115E59", "#0D9488", "#99F6E4")),
    load_member_photo("member3", make_default_avatar("#E0E7FF", "#312E81", "#4F46E5", "#C7D2FE"))
]

# ==============================================================================
# SAMPLE IMAGE GENERATOR FOR 2D MATRIX TRANSFORMATION STUDIO
# ==============================================================================
def generate_sample_grid_image():
    w, h = 480, 360
    img = Image.new("RGB", (w, h), (241, 245, 249))
    draw = ImageDraw.Draw(img)

    for x in range(0, w, 30):
        draw.line([(x, 0), (x, h)], fill=(203, 213, 225), width=1)
    for y in range(0, h, 30):
        draw.line([(0, y), (w, y)], fill=(203, 213, 225), width=1)

    draw.line([(w // 2, 0), (w // 2, h)], fill=(148, 163, 184), width=2)
    draw.line([(0, h // 2), (w, h // 2)], fill=(148, 163, 184), width=2)

    draw.rounded_rectangle([90, 75, 390, 285], radius=24, fill=(255, 255, 255), outline=(37, 99, 235), width=4)
    draw.polygon([(240, 105), (165, 225), (315, 225)], fill=(59, 130, 246), outline=(29, 78, 216))
    draw.ellipse([215, 155, 265, 205], fill=(20, 184, 166), outline=(15, 118, 110), width=3)
    draw.text((168, 242), "LINEAR ALGEBRA 2D", fill=(15, 23, 42))
    return img

# ==============================================================================
# CLEAN NORDIC SLATE & OCEAN BLUE CSS (EYE-PLEASING & HIGH READABILITY)
# ==============================================================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&family=JetBrains+Mono:wght@500;700&display=swap');

    .stApp {
        background-color: #F4F6F9;
        color: #1E293B;
        font-family: 'Inter', sans-serif;
    }
    h1, h2, h3, h4 {
        font-family: 'Plus Jakarta Sans', sans-serif !important;
        color: #0F172A !important;
        letter-spacing: -0.02em;
    }
    p, label, .stMarkdown {
        color: #334155;
    }

    /* Clean Calm Sidebar */
    [data-testid="stSidebar"] {
        background-color: #EEF2F6;
        border-right: 1px solid #CBD5E1;
    }
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] span {
        color: #0F172A;
    }
    [data-testid="stSidebar"] .stButton > button {
        width: 100%;
        border-radius: 12px;
        padding: 0.72rem 0.95rem;
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-weight: 700;
        font-size: 0.88rem;
        letter-spacing: 0.02em;
        text-align: left;
        margin-bottom: 0.4rem;
        transition: all 0.18s ease;
    }
    [data-testid="stSidebar"] button[kind="primary"] {
        background: linear-gradient(135deg, #1D4ED8 0%, #2563EB 100%) !important;
        color: #FFFFFF !important;
        border: none !important;
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.25) !important;
    }
    [data-testid="stSidebar"] button[kind="primary"] * {
        color: #FFFFFF !important;
    }
    [data-testid="stSidebar"] button[kind="secondary"] {
        background-color: #FFFFFF !important;
        color: #1E293B !important;
        border: 1px solid #CBD5E1 !important;
        box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04) !important;
    }
    [data-testid="stSidebar"] button[kind="secondary"]:hover {
        background-color: #E0F2FE !important;
        border-color: #38BDF8 !important;
        color: #0369A1 !important;
    }

    /* General Buttons */
    .stButton > button {
        background-color: #FFFFFF;
        color: #1E293B;
        border: 1px solid #CBD5E1;
        border-radius: 10px;
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-weight: 600;
        box-shadow: 0 1px 4px rgba(15, 23, 42, 0.05);
        transition: all 0.18s ease;
    }
    .stButton > button:hover {
        background-color: #EFF6FF;
        border-color: #3B82F6;
        color: #1D4ED8;
    }

    /* Crisp Hero Header */
    .hero-box {
        background: linear-gradient(135deg, #FFFFFF 0%, #F8FAFC 100%);
        border: 1px solid #DCE4EE;
        border-left: 5px solid #2563EB;
        box-shadow: 0 4px 20px rgba(15, 23, 42, 0.04);
        padding: 1.5rem 1.85rem;
        border-radius: 18px;
        margin-bottom: 1.5rem;
    }
    .hero-pill {
        display: inline-block;
        background-color: #EFF6FF;
        color: #1D4ED8;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.74rem;
        font-weight: 700;
        padding: 4px 11px;
        border-radius: 999px;
        border: 1px solid #BFDBFE;
        margin-bottom: 0.55rem;
    }
    .hero-title {
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 2.0rem;
        font-weight: 800;
        color: #0F172A;
        margin: 0;
        line-height: 1.18;
    }
    .hero-desc {
        font-size: 0.95rem;
        color: #475569;
        margin-top: 0.45rem;
        margin-bottom: 0;
    }

    /* Aligned Team Member Cards */
    .member-card {
        background: #FFFFFF;
        border: 1px solid #DCE4EE;
        border-radius: 20px;
        padding: 1.65rem 1.25rem;
        text-align: center;
        box-shadow: 0 6px 20px rgba(15, 23, 42, 0.05);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: flex-start;
        min-height: 365px;
    }
    .member-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 10px 26px rgba(37, 99, 235, 0.10);
    }
    .member-photo {
        width: 122px !important;
        height: 122px !important;
        min-width: 122px !important;
        min-height: 122px !important;
        max-width: 122px !important;
        max-height: 122px !important;
        border-radius: 50% !important;
        object-fit: cover !important;
        object-position: center 20% !important;
        display: block !important;
        margin: 0 auto 0.95rem auto !important;
        border: 3px solid #DBEAFE !important;
        box-shadow: 0 4px 14px rgba(15, 23, 42, 0.12) !important;
    }
    .member-badge {
        display: inline-block;
        padding: 3px 13px;
        border-radius: 999px;
        font-size: 0.73rem;
        font-weight: 700;
        font-family: 'JetBrains Mono', monospace;
        margin-bottom: 0.4rem;
    }
    .member-name {
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-weight: 700;
        font-size: 1.2rem;
        line-height: 1.25;
        color: #0F172A;
        text-align: center;
        width: 100%;
        min-height: 3.1rem;
        display: flex;
        align-items: center;
        justify-content: center;
        margin: 0.2rem 0 0.25rem 0;
    }
    .member-id {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.83rem;
        color: #64748B;
        text-align: center;
        width: 100%;
        margin-bottom: 0.85rem;
    }
    .member-role {
        border-top: 1px dashed #CBD5E1;
        padding-top: 0.75rem;
        font-size: 0.89rem;
        color: #475569;
        text-align: center;
        width: 100%;
        line-height: 1.45;
    }

    /* Best Match Winner Card */
    .winner-box {
        background: #FFFFFF;
        border: 1.5px solid #93C5FD;
        box-shadow: 0 8px 24px rgba(37, 99, 235, 0.08);
        border-radius: 20px;
        padding: 1.5rem 1.7rem;
        margin-bottom: 1.3rem;
    }
    .match-chip {
        display: inline-block;
        background: linear-gradient(135deg, #1D4ED8 0%, #0D9488 100%);
        color: #FFFFFF;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.77rem;
        font-weight: 700;
        padding: 4px 12px;
        border-radius: 999px;
        margin-bottom: 0.5rem;
    }
    .price-tag {
        display: inline-block;
        background-color: #CCFBF1;
        color: #0F766E;
        font-family: 'JetBrains Mono', monospace;
        font-weight: 700;
        font-size: 1.02rem;
        padding: 5px 14px;
        border-radius: 10px;
        border: 1px solid #99F6E4;
    }
    .spec-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(205px, 1fr));
        gap: 0.75rem;
        margin-top: 1rem;
    }
    .spec-box {
        background-color: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 0.7rem 0.9rem;
    }
    .spec-lbl {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.69rem;
        font-weight: 700;
        color: #64748B;
        text-transform: uppercase;
    }
    .spec-txt {
        font-weight: 700;
        font-size: 0.92rem;
        color: #0F172A;
        margin-top: 2px;
    }
    .soft-card {
        background: #FFFFFF;
        border: 1px solid #DCE4EE;
        border-radius: 16px;
        padding: 1.15rem 1.3rem;
        box-shadow: 0 4px 14px rgba(15, 23, 42, 0.04);
        margin-bottom: 1rem;
    }

    /* Styled Matrix Transformation Cards */
    .op-card-header {
        background: #FFFFFF;
        border: 1px solid #DCE4EE;
        border-radius: 14px;
        padding: 0.75rem 1rem;
        margin-bottom: 0.55rem;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03);
    }
    .op-badge {
        display: inline-block;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.72rem;
        font-weight: 700;
        padding: 3px 10px;
        border-radius: 999px;
        margin-bottom: 0.25rem;
    }
    .op-title {
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 1.04rem;
        font-weight: 800;
        color: #0F172A;
        margin: 0;
    }
    .op-sub {
        font-size: 0.8rem;
        color: #64748B;
        margin: 0.15rem 0 0 0;
    }
    .matrix-box {
        background: #FFFFFF;
        border: 1.5px solid #BFDBFE;
        border-radius: 18px;
        padding: 1.25rem 1.4rem;
        box-shadow: 0 6px 20px rgba(37, 99, 235, 0.06);
        margin-bottom: 1rem;
    }

    /* Clean Tabs & Metrics */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: #FFFFFF;
        border: 1px solid #CBD5E1;
        border-radius: 10px;
        padding: 8px 16px;
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-weight: 700;
        color: #334155;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #1D4ED8 0%, #2563EB 100%) !important;
        color: #FFFFFF !important;
        border-color: transparent !important;
    }
    [data-testid="stMetric"] {
        background-color: #FFFFFF;
        border: 1px solid #DCE4EE;
        box-shadow: 0 4px 12px rgba(15, 23, 42, 0.04);
        padding: 0.95rem 1.1rem;
        border-radius: 14px;
    }
</style>
""", unsafe_allow_html=True)

# ==============================================================================
# REAL MARKET LAPTOP DATASET (2026)
# ==============================================================================
def load_initial_laptops():
    return pd.DataFrame([
        {
            "Model": "Axioo Hype 5 AMD X5-2", "OS": "Windows 11", "Price_IDR_M": 6.40,
            "Processor": "AMD Ryzen 5 7430U", "GPU": "AMD Radeon Graphics",
            "RAM": "16 GB DDR4", "Storage": "512 GB NVMe SSD",
            "Display": '14.0" FHD IPS (1920 x 1080 px)', "Weight_Kg": 1.41,
            "CPU": 6.8, "Graphics": 4.2, "Display_Score": 6.5, "Portability": 8.4,
            "Battery": 7.0, "Memory": 7.6, "Build": 6.2, "Value": 9.6
        },
        {
            "Model": "ASUS Vivobook Go 14 E1404FA", "OS": "Windows 11", "Price_IDR_M": 8.50,
            "Processor": "AMD Ryzen 5 7520U", "GPU": "AMD Radeon 610M",
            "RAM": "16 GB LPDDR5", "Storage": "512 GB NVMe SSD",
            "Display": '14.0" FHD (1920 x 1080 px)', "Weight_Kg": 1.38,
            "CPU": 6.5, "Graphics": 4.0, "Display_Score": 6.4, "Portability": 8.8,
            "Battery": 7.8, "Memory": 7.8, "Build": 7.2, "Value": 9.0
        },
        {
            "Model": "Lenovo IdeaPad Slim 3 14ABR8", "OS": "Windows 11", "Price_IDR_M": 10.49,
            "Processor": "AMD Ryzen 7 5825U", "GPU": "AMD Radeon Graphics",
            "RAM": "16 GB DDR4", "Storage": "512 GB NVMe SSD",
            "Display": '14.0" FHD IPS 300 nits (1920 x 1080 px)', "Weight_Kg": 1.37,
            "CPU": 7.6, "Graphics": 4.6, "Display_Score": 7.2, "Portability": 8.7,
            "Battery": 7.9, "Memory": 7.8, "Build": 7.5, "Value": 8.8
        },
        {
            "Model": "Acer Swift Go 14 OLED", "OS": "Windows 11", "Price_IDR_M": 13.99,
            "Processor": "Intel Core Ultra 5 125H", "GPU": "Intel Arc Graphics",
            "RAM": "16 GB LPDDR5X", "Storage": "512 GB Gen4 SSD",
            "Display": '14.0" 2.8K OLED 90Hz (2880 x 1800 px)', "Weight_Kg": 1.32,
            "CPU": 8.2, "Graphics": 6.2, "Display_Score": 9.4, "Portability": 9.0,
            "Battery": 8.3, "Memory": 8.0, "Build": 8.2, "Value": 8.5
        },
        {
            "Model": "Lenovo LOQ 15IAX9 RTX 3050", "OS": "Windows 11", "Price_IDR_M": 13.50,
            "Processor": "Intel Core i5-12450HX", "GPU": "NVIDIA RTX 3050 6GB",
            "RAM": "16 GB DDR5", "Storage": "512 GB Gen4 SSD",
            "Display": '15.6" FHD IPS 144Hz 100% sRGB (1920 x 1080 px)', "Weight_Kg": 2.38,
            "CPU": 8.4, "Graphics": 8.2, "Display_Score": 8.0, "Portability": 4.5,
            "Battery": 5.2, "Memory": 8.2, "Build": 7.8, "Value": 8.7
        },
        {
            "Model": "Apple MacBook Air 13 M2", "OS": "macOS", "Price_IDR_M": 14.99,
            "Processor": "Apple M2 (8-Core CPU)", "GPU": "Apple 8-Core GPU",
            "RAM": "16 GB Unified Memory", "Storage": "256 GB SSD",
            "Display": '13.6" Liquid Retina IPS (2560 x 1664 px)', "Weight_Kg": 1.24,
            "CPU": 8.3, "Graphics": 6.4, "Display_Score": 8.8, "Portability": 9.6,
            "Battery": 9.6, "Memory": 7.2, "Build": 9.4, "Value": 8.0
        },
        {
            "Model": "HP Victus 15 RTX 4050", "OS": "Windows 11", "Price_IDR_M": 16.50,
            "Processor": "Intel Core i5-13420H", "GPU": "NVIDIA RTX 4050 6GB",
            "RAM": "16 GB DDR4", "Storage": "512 GB Gen4 SSD",
            "Display": '15.6" FHD IPS 144Hz (1920 x 1080 px)', "Weight_Kg": 2.29,
            "CPU": 8.6, "Graphics": 8.9, "Display_Score": 7.6, "Portability": 4.8,
            "Battery": 5.6, "Memory": 8.2, "Build": 7.6, "Value": 8.4
        },
        {
            "Model": "ASUS Zenbook 14 OLED UX3405", "OS": "Windows 11", "Price_IDR_M": 19.49,
            "Processor": "Intel Core Ultra 7 155H", "GPU": "Intel Arc Graphics",
            "RAM": "16 GB LPDDR5X", "Storage": "1 TB Gen4 SSD",
            "Display": '14.0" 3K Lumina OLED 120Hz (2880 x 1800 px)', "Weight_Kg": 1.20,
            "CPU": 8.8, "Graphics": 6.8, "Display_Score": 9.7, "Portability": 9.5,
            "Battery": 8.9, "Memory": 8.8, "Build": 9.2, "Value": 7.6
        },
        {
            "Model": "Apple MacBook Air 13 M3", "OS": "macOS", "Price_IDR_M": 18.99,
            "Processor": "Apple M3 (8-Core CPU)", "GPU": "Apple 10-Core GPU",
            "RAM": "16 GB Unified Memory", "Storage": "512 GB SSD",
            "Display": '13.6" Liquid Retina IPS (2560 x 1664 px)', "Weight_Kg": 1.24,
            "CPU": 8.9, "Graphics": 7.0, "Display_Score": 8.9, "Portability": 9.6,
            "Battery": 9.7, "Memory": 8.4, "Build": 9.5, "Value": 7.5
        },
        {
            "Model": "ASUS ROG Zephyrus G14 OLED", "OS": "Windows 11", "Price_IDR_M": 28.99,
            "Processor": "AMD Ryzen 9 8945HS", "GPU": "NVIDIA RTX 4060 8GB",
            "RAM": "16 GB LPDDR5X", "Storage": "1 TB Gen4 SSD",
            "Display": '14.0" 3K ROG Nebula OLED 120Hz (2880 x 1800 px)', "Weight_Kg": 1.50,
            "CPU": 9.5, "Graphics": 9.4, "Display_Score": 9.8, "Portability": 8.5,
            "Battery": 7.5, "Memory": 8.9, "Build": 9.6, "Value": 6.2
        },
        {
            "Model": "Lenovo ThinkPad X1 Carbon Gen 12", "OS": "Windows 11", "Price_IDR_M": 32.19,
            "Processor": "Intel Core Ultra 7 155U", "GPU": "Intel Graphics",
            "RAM": "32 GB LPDDR5X", "Storage": "1 TB Gen4 SSD",
            "Display": '14.0" WUXGA IPS Anti-Glare (1920 x 1200 px)', "Weight_Kg": 1.09,
            "CPU": 8.7, "Graphics": 6.0, "Display_Score": 8.5, "Portability": 9.9,
            "Battery": 9.1, "Memory": 9.6, "Build": 9.9, "Value": 5.5
        },
        {
            "Model": "Apple MacBook Pro 14 M3 Pro", "OS": "macOS", "Price_IDR_M": 34.99,
            "Processor": "Apple M3 Pro (11-Core CPU)", "GPU": "Apple 14-Core GPU",
            "RAM": "18 GB Unified Memory", "Storage": "512 GB SSD",
            "Display": '14.2" Liquid Retina XDR 120Hz (3024 x 1964 px)', "Weight_Kg": 1.61,
            "CPU": 9.7, "Graphics": 8.8, "Display_Score": 9.9, "Portability": 8.2,
            "Battery": 9.8, "Memory": 9.0, "Build": 9.8, "Value": 5.2
        }
    ])

if "laptop_df" not in st.session_state or "Price_IDR_M" not in st.session_state.laptop_df.columns:
    st.session_state.laptop_df = load_initial_laptops()

if "active_page" not in st.session_state:
    st.session_state.active_page = "team"

if "team_members" not in st.session_state or "Photo" not in st.session_state.team_members[0]:
    st.session_state.team_members = [
        {
            "Name": "Reyfa Nabila Putri (Team Leader)", "ID": "004202500123",
            "Role": "Vector Space Modeling (R⁸) & Cosine Similarity Engine",
            "Photo": DEFAULT_AVATARS[0], "BadgeBg": "#DBEAFE", "BadgeColor": "#1D4ED8"
        },
        {
            "Name": "Bunga Gembira", "ID": "004202300037",
            "Role": "Matrix Operations, Gaussian Elimination, Inverse & Eigenvalues",
            "Photo": DEFAULT_AVATARS[1], "BadgeBg": "#CCFBF1", "BadgeColor": "#0F766E"
        },
        {
            "Name": "Kenzie Adityawarman", "ID": "00420250008",
            "Role": "2D Matrix Image Transformations & UI/UX Visualization",
            "Photo": DEFAULT_AVATARS[2], "BadgeBg": "#E0E7FF", "BadgeColor": "#4338CA"
        }
    ]

if "q_vals" not in st.session_state or len(st.session_state.q_vals) != 8:
    st.session_state.q_vals = [8.0, 6.0, 7.5, 8.5, 8.5, 8.0, 7.5, 8.5]

FEATURE_COLS = ["CPU", "Graphics", "Display_Score", "Portability", "Battery", "Memory", "Build", "Value"]

# ==============================================================================
# SIDEBAR NAVIGATION (4 MENUS WITH ACTIVE HIGHLIGHT)
# ==============================================================================
with st.sidebar:
    st.markdown("### 📐 Linear Algebra Project")
    st.caption("LAPTOP RECOMMENDER & MATRIX LAB")
    st.markdown("---")

    nav_items = [
        ("team", "👥  1. TEAM PROFILES"),
        ("recommender", "💻  2. LAPTOP RECOMMENDER"),
        ("mathlab", "🧮  3. 10 BIG IDEAS LAB"),
        ("transform", "🖼️  4. 2D MATRIX TRANSFORM")
    ]
    for page_key, page_label in nav_items:
        btn_type = "primary" if st.session_state.active_page == page_key else "secondary"
        if st.button(page_label, key=f"nav_{page_key}", type=btn_type):
            st.session_state.active_page = page_key
            st.rerun()

    st.markdown("---")
    st.markdown(f"**Catalog Size:** `{len(st.session_state.laptop_df)} Laptops`")
    st.markdown("**Vector Space:** `R⁸ (8 Criteria)`")
    st.markdown("**Image Engine:** `3×3 Affine Matrix`")

df = st.session_state.laptop_df

# ==============================================================================
# PAGE 1: TEAM PROFILES (3 MEMBERS WITH PHOTOS)
# ==============================================================================
if st.session_state.active_page == "team":
    st.markdown("""
    <div class="hero-box">
        <div class="hero-pill">MENU 01 // RESEARCH GROUP</div>
        <h1 class="hero-title">Meet Our Team</h1>
        <p class="hero-desc">Linear Algebra Project — Applying the 10 Big Ideas of Linear Algebra and 2D Matrix Transformations to interactive applications.</p>
    </div>
    """, unsafe_allow_html=True)

    cols = st.columns(3)
    for idx, member in enumerate(st.session_state.team_members):
        with cols[idx]:
            st.markdown(f"""
            <div class="member-card">
                <img src="{member['Photo']}" class="member-photo" alt="{member['Name']}"/>
                <div>
                    <span class="member-badge" style="background:{member['BadgeBg']}; color:{member['BadgeColor']};">
                        MEMBER 0{idx+1}
                    </span>
                </div>
                <div class="member-name">{member['Name']}</div>
                <div class="member-id">Student ID · {member['ID']}</div>
                <div class="member-role">{member['Role']}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("### ✏️ Customize Team Profiles & Upload Photos")
    with st.form("edit_team_form"):
        updated_members = []
        for idx, member in enumerate(st.session_state.team_members):
            st.markdown(f"**Member 0{idx+1}**")
            c1, c2, c3, c4 = st.columns([1.3, 0.9, 1.8, 1.3])
            with c1:
                nama = st.text_input("Full Name", value=member["Name"], key=f"nama_{idx}")
            with c2:
                nim = st.text_input("Student ID", value=member["ID"], key=f"nim_{idx}")
            with c3:
                peran = st.text_input("Project Contribution", value=member["Role"], key=f"peran_{idx}")
            with c4:
                uploaded_photo = st.file_uploader("Upload Photo", type=["png", "jpg", "jpeg", "webp"], key=f"photo_{idx}")

            photo_uri = member["Photo"]
            if uploaded_photo is not None:
                raw_bytes = uploaded_photo.getvalue()
                mime = uploaded_photo.type or "image/png"
                b64_img = base64.b64encode(raw_bytes).decode("utf-8")
                photo_uri = f"data:{mime};base64,{b64_img}"

            updated_members.append({
                "Name": nama, "ID": nim, "Role": peran, "Photo": photo_uri,
                "BadgeBg": member["BadgeBg"], "BadgeColor": member["BadgeColor"]
            })

        if st.form_submit_button("Save Team Profiles"):
            st.session_state.team_members = updated_members
            st.success("Team profiles and photos have been updated!")
            st.rerun()

# ==============================================================================
# PAGE 2: LAPTOP RECOMMENDER
# ==============================================================================
elif st.session_state.active_page == "recommender":
    st.markdown("""
    <div class="hero-box">
        <div class="hero-pill">MENU 02 // HARDWARE MATCHER</div>
        <h1 class="hero-title">Laptop Recommendation System</h1>
        <p class="hero-desc">Set your maximum budget in IDR and answer 8 simple lifestyle questions. Our vector engine calculates the closest cosine angle match from real market laptops.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("**✨ Quick Lifestyle Presets:**")
    p1, p2, p3, p4, p5 = st.columns(5)
    if p1.button("🎓 College & Office"):
        st.session_state.q_vals = [7.0, 4.0, 7.0, 9.0, 9.0, 7.5, 7.5, 9.5]
        st.rerun()
    if p2.button("👩‍💻 Coding & Data"):
        st.session_state.q_vals = [9.0, 5.5, 8.0, 8.5, 8.5, 9.5, 8.5, 7.5]
        st.rerun()
    if p3.button("🎨 Design & Editing"):
        st.session_state.q_vals = [8.5, 8.5, 10.0, 7.5, 7.5, 9.0, 8.5, 7.0]
        st.rerun()
    if p4.button("🎮 3D Gaming"):
        st.session_state.q_vals = [9.5, 10.0, 8.5, 4.0, 4.5, 9.0, 8.0, 8.0]
        st.rerun()
    if p5.button("✈️ Ultralight Travel"):
        st.session_state.q_vals = [7.5, 4.5, 8.5, 10.0, 9.8, 8.0, 9.5, 6.5]
        st.rerun()

    st.markdown("---")

    f1, f2 = st.columns([2, 1])
    with f1:
        max_budget = st.slider(
            "💰 Maximum Budget (in Million IDR):",
            min_value=6.0, max_value=40.0, value=35.0, step=0.5, format="Rp %.1f Million"
        )
    with f2:
        os_filter = st.selectbox("🖥️ Operating System:", ["All OS", "Windows 11", "macOS"])

    st.subheader("01 · Rate Your 8 Daily Priorities (Scale 1 – 10)")
    q_col1, q_col2 = st.columns(2)
    questions_en = [
        "Q1 · Heavy multitasking & fast processor speed",
        "Q2 · Dedicated graphics for 3D gaming or video rendering",
        "Q3 · Sharp display resolution & color accuracy (OLED / Retina)",
        "Q4 · Lightweight portability for commuting & campus life",
        "Q5 · All-day battery endurance without carrying a charger",
        "Q6 · Spacious RAM (16GB+) & fast SSD storage capacity",
        "Q7 · Premium build durability for long-term daily use",
        "Q8 · Price-to-performance efficiency (best specs per Rupiah)"
    ]

    new_q = []
    for i, q_text in enumerate(questions_en):
        target_col = q_col1 if i < 4 else q_col2
        with target_col:
            val = st.slider(q_text, 1.0, 10.0, float(st.session_state.q_vals[i]), 0.5, key=f"slider_q_{i}")
            new_q.append(val)
    st.session_state.q_vals = new_q

    filtered_df = df[df["Price_IDR_M"] <= max_budget].copy()
    if os_filter != "All OS":
        filtered_df = filtered_df[filtered_df["OS"] == os_filter].copy()

    st.markdown("---")
    st.subheader("02 · Your Best Matched Laptops")

    if len(filtered_df) == 0:
        st.warning("No laptops match your current budget and OS filter. Try increasing the budget slider above.")
    else:
        u = np.array(st.session_state.q_vals, dtype=float)
        u_unit = u / np.linalg.norm(u)
        A = filtered_df[FEATURE_COLS].to_numpy(dtype=float)
        A_unit = A / np.linalg.norm(A, axis=1, keepdims=True)
        scores = A_unit @ u_unit
        angles = np.degrees(np.arccos(np.clip(scores, -1.0, 1.0)))

        filtered_df["Cosine_Score"] = np.round(scores, 4)
        filtered_df["Angle_Deg"] = np.round(angles, 2)
        filtered_df["Match_%"] = np.round(scores * 100, 1)
        ranked_df = filtered_df.sort_values(by="Match_%", ascending=False).reset_index(drop=True)

        top = ranked_df.iloc[0]
        st.markdown(f"""
        <div class="winner-box">
            <div class="match-chip">🏆 BEST MATCH #01 · {top['Match_%']}% COMPATIBILITY (θ = {top['Angle_Deg']}°)</div>
            <div style="display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:10px; margin-top:0.3rem;">
                <h2 style="margin:0; font-size:1.75rem;">{top['Model']}</h2>
                <span class="price-tag">Rp {top['Price_IDR_M']:.2f} Million</span>
            </div>
            <p style="margin:0.5rem 0 0 0; color:#475569; font-size:0.95rem;">
                <b>Processor:</b> {top['Processor']}  •  <b>Graphics:</b> {top['GPU']}  •  <b>OS:</b> {top['OS']}
            </p>
            <div class="spec-grid">
                <div class="spec-box">
                    <div class="spec-lbl">MEMORY (RAM)</div>
                    <div class="spec-txt">{top['RAM']}</div>
                </div>
                <div class="spec-box">
                    <div class="spec-lbl">STORAGE CAPACITY</div>
                    <div class="spec-txt">{top['Storage']}</div>
                </div>
                <div class="spec-box">
                    <div class="spec-lbl">SCREEN SIZE & RESOLUTION</div>
                    <div class="spec-txt">{top['Display']}</div>
                </div>
                <div class="spec-box">
                    <div class="spec-lbl">DEVICE WEIGHT</div>
                    <div class="spec-txt">{top['Weight_Kg']} kg</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        if len(ranked_df) > 1:
            r_cols = st.columns(min(2, len(ranked_df) - 1))
            for idx_r in range(min(2, len(ranked_df) - 1)):
                item = ranked_df.iloc[idx_r + 1]
                with r_cols[idx_r]:
                    st.markdown(f"""
                    <div class="soft-card">
                        <div style="font-family:'JetBrains Mono',monospace; font-size:0.75rem; font-weight:700; color:#1D4ED8;">
                            RUNNER-UP #0{idx_r+2} · {item['Match_%']}% MATCH (θ = {item['Angle_Deg']}°)
                        </div>
                        <h4 style="margin:0.25rem 0;">{item['Model']} — Rp {item['Price_IDR_M']:.2f}M</h4>
                        <div style="font-size:0.85rem; color:#64748B; margin-bottom:0.6rem;">{item['Processor']} · {item['GPU']}</div>
                        <div style="font-size:0.84rem; background:#F8FAFC; padding:0.6rem 0.75rem; border-radius:10px; border:1px solid #E2E8F0;">
                            <b>RAM:</b> {item['RAM']}  |  <b>Storage:</b> {item['Storage']}<br>
                            <b>Display:</b> {item['Display']}  |  <b>Weight:</b> {item['Weight_Kg']} kg
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

        st.markdown("**📊 Full Ranked Catalog Within Your Budget:**")
        display_df = ranked_df[[
            "Model", "Price_IDR_M", "RAM", "Storage", "Display", "Weight_Kg", "OS", "Match_%", "Angle_Deg"
        ]].rename(columns={
            "Price_IDR_M": "Price (Million IDR)",
            "Weight_Kg": "Weight (kg)",
            "Match_%": "Match (%)",
            "Angle_Deg": "Angle θ (°)"
        })
        st.dataframe(display_df, use_container_width=True)

    with st.expander("➕ Add a New Laptop Candidate to the Matrix"):
        with st.form("add_laptop_form", clear_on_submit=True):
            c1, c2, c3 = st.columns(3)
            with c1:
                m_nama = st.text_input("Laptop Model Name", placeholder="e.g., ASUS TUF Gaming A15")
                m_harga = st.number_input("Price (Million IDR)", 3.0, 80.0, 14.5, 0.1)
                m_os = st.selectbox("Operating System", ["Windows 11", "macOS"])
            with c2:
                m_cpu_txt = st.text_input("Processor", placeholder="e.g., AMD Ryzen 7 7735HS")
                m_gpu_txt = st.text_input("Graphics (GPU)", placeholder="e.g., NVIDIA RTX 4050 6GB")
                m_berat = st.number_input("Weight (kg)", 0.8, 4.0, 1.5, 0.05)
            with c3:
                m_ram = st.text_input("RAM Capacity", placeholder="e.g., 16 GB DDR5")
                m_ssd = st.text_input("Storage", placeholder="e.g., 512 GB NVMe SSD")
                m_layar = st.text_input("Screen Size & Resolution", placeholder='e.g., 15.6" FHD (1920 x 1080 px)')

            st.write("**Dimension Scores (1 – 10) for Linear Algebra Computation:**")
            s_cols = st.columns(4)
            s_vals = []
            for idx_s, label_s in enumerate(["CPU", "Graphics", "Display", "Portability", "Battery", "Memory", "Build", "Value"]):
                with s_cols[idx_s % 4]:
                    s_vals.append(st.number_input(label_s, 1.0, 10.0, 7.5, 0.5, key=f"new_s_{idx_s}"))

            if st.form_submit_button("Add Laptop to Matrix"):
                if m_nama.strip():
                    new_row = pd.DataFrame([{
                        "Model": m_nama.strip(), "OS": m_os, "Price_IDR_M": m_harga,
                        "Processor": m_cpu_txt or "Standard Processor", "GPU": m_gpu_txt or "Integrated Graphics",
                        "RAM": m_ram or "16 GB RAM", "Storage": m_ssd or "512 GB SSD",
                        "Display": m_layar or '14.0" FHD (1920 x 1080 px)', "Weight_Kg": m_berat,
                        "CPU": s_vals[0], "Graphics": s_vals[1], "Display_Score": s_vals[2], "Portability": s_vals[3],
                        "Battery": s_vals[4], "Memory": s_vals[5], "Build": s_vals[6], "Value": s_vals[7]
                    }])
                    st.session_state.laptop_df = pd.concat([st.session_state.laptop_df, new_row], ignore_index=True)
                    st.success(f"**{m_nama}** has been added to the catalog matrix!")
                    st.rerun()
                else:
                    st.error("Laptop model name is required.")

# ==============================================================================
# PAGE 3: 10 BIG IDEAS OF LINEAR ALGEBRA LABORATORY
# ==============================================================================
elif st.session_state.active_page == "mathlab":
    st.markdown("""
    <div class="hero-box">
        <div class="hero-pill">MENU 03 // MATHEMATICAL ENGINE</div>
        <h1 class="hero-title">10 Big Ideas of Linear Algebra Lab</h1>
        <p class="hero-desc">Live mathematical verification computed directly from your preference vector (u ∈ R⁸) and the laptop specification matrix (A).</p>
    </div>
    """, unsafe_allow_html=True)

    u = np.array(st.session_state.q_vals, dtype=float)
    u_norm = np.linalg.norm(u)
    u_unit = u / u_norm

    A = df[FEATURE_COLS].to_numpy(dtype=float)
    A_unit = A / np.linalg.norm(A, axis=1, keepdims=True)
    scores = A_unit @ u_unit

    tab_a, tab_b, tab_c = st.tabs([
        "01–03 · Vectors, Dot Product & Span",
        "04–09 · Matrices, Det, Elimination, Inverse & Rank",
        "10 · Eigenvalues & Eigenvectors (PCA)"
    ])

    with tab_a:
        st.subheader("1. Vectors & 2. Dot Product")
        pilih_lpt = st.selectbox("Select a laptop to inspect its vector angle against your user vector:", df["Model"])
        row_v = df[df["Model"] == pilih_lpt].iloc[0]
        v = row_v[FEATURE_COLS].to_numpy(dtype=float)
        v_norm = np.linalg.norm(v)
        dot_uv = float(np.dot(u, v))
        cos_t = dot_uv / (u_norm * v_norm)
        theta = np.degrees(np.arccos(np.clip(cos_t, -1.0, 1.0)))

        c_left, c_right = st.columns([1, 1.2])
        with c_left:
            st.latex(rf"\mathbf{{u}} = {np.round(u, 1).tolist()} \quad (\|\mathbf{{u}}\| = {u_norm:.3f})")
            st.latex(rf"\mathbf{{v}} = {np.round(v, 1).tolist()} \quad (\|\mathbf{{v}}\| = {v_norm:.3f})")
            st.latex(rf"\mathbf{{u}} \cdot \mathbf{{v}} = \sum_{{i=1}}^{{8}} u_i v_i = {dot_uv:.2f}")
            st.latex(rf"\cos\theta = \frac{{\mathbf{{u}} \cdot \mathbf{{v}}}}{{\|\mathbf{{u}}\|\|\mathbf{{v}}\|}} = {cos_t:.4f} \implies \theta = {theta:.2f}^\circ")
            st.markdown(f"""
            <div class="soft-card">
                <b>Selected Hardware Specs:</b><br>
                RAM: {row_v['RAM']} • Storage: {row_v['Storage']}<br>
                Display: {row_v['Display']}
            </div>
            """, unsafe_allow_html=True)

        with c_right:
            fig3d = go.Figure()
            fig3d.add_trace(go.Scatter3d(
                x=[0, u[0]], y=[0, u[1]], z=[0, u[3]],
                mode="lines+markers+text", name="User Vector (u)",
                text=["", "User (u)"], line=dict(color="#0D9488", width=8),
                marker=dict(size=5, color="#0D9488")
            ))
            fig3d.add_trace(go.Scatter3d(
                x=[0, v[0]], y=[0, v[1]], z=[0, v[3]],
                mode="lines+markers+text", name=pilih_lpt,
                text=["", pilih_lpt], line=dict(color="#2563EB", width=8),
                marker=dict(size=5, color="#2563EB")
            ))
            fig3d.update_layout(
                title="3D Vector Projection (CPU, Graphics, Portability)",
                paper_bgcolor="#FFFFFF",
                font=dict(family="Inter", color="#0F172A"),
                scene=dict(
                    bgcolor="#F8FAFC",
                    xaxis_title="CPU", yaxis_title="Graphics", zaxis_title="Portability",
                    xaxis=dict(range=[0, 10]), yaxis=dict(range=[0, 10]), zaxis=dict(range=[0, 10])
                ),
                margin=dict(l=0, r=0, b=0, t=40), height=390
            )
            st.plotly_chart(fig3d, use_container_width=True)

        st.markdown("---")
        st.subheader("3. Span & Linear Independence")
        st.write(r"Select **4 laptops** to form matrix $S \in \mathbb{R}^{8 \times 4}$ and test whether their specification profiles are linearly independent ($\text{rank}(S) = 4$).")
        sel_4 = st.multiselect(
            "Select exactly 4 laptops:",
            df["Model"].tolist(),
            default=df["Model"].tolist()[:4],
            max_selections=4
        )
        if len(sel_4) == 4:
            sub_s = df[df["Model"].isin(sel_4)]
            S = sub_s[FEATURE_COLS].to_numpy(dtype=float).T
            r_S = int(np.linalg.matrix_rank(S))
            st.dataframe(pd.DataFrame(S, columns=sub_s["Model"].tolist(), index=FEATURE_COLS), use_container_width=True)
            if r_S == 4:
                st.success(rf"Linearly Independent! rank(S) = {r_S}. These 4 laptops form a valid 4-dimensional subspace basis in R⁸.")
            else:
                st.warning(rf"Linearly Dependent! rank(S) = {r_S} < 4. At least one profile is a linear combination of the others.")
        else:
            st.info("Please select 4 laptops above to evaluate Span & Linear Independence.")

    with tab_b:
        st.subheader("4. Matrices & 5. Matrix Multiplication")
        st.write(rf"Row-normalized catalog matrix $\hat{{A}} \in \mathbb{{R}}^{{{len(df)} \times 8}}$ multiplied by unit preference vector $\hat{{\mathbf{{u}}}} \in \mathbb{{R}}^8$ yields the similarity score vector $\mathbf{{s}} = \hat{{A}}\hat{{\mathbf{{u}}}}$.")
        mult_df = pd.DataFrame({
            "Laptop Model": df["Model"],
            "Cosine Score (Â û)": np.round(scores, 4),
            "Match (%)": np.round(scores * 100, 1)
        }).sort_values(by="Match (%)", ascending=False).reset_index(drop=True)
        st.dataframe(mult_df, use_container_width=True)

        st.markdown("---")
        st.subheader("6. Determinant · 7. Systems Elimination · 8. Inverse · 9. Rank")
        st.write(r"A square matrix $M \in \mathbb{R}^{4 \times 4}$ is constructed from the top 4 laptops across 4 core dimensions (`CPU, Graphics, Portability, Battery`) to solve $M\mathbf{x} = \mathbf{b}$.")

        top4_idx = np.argsort(scores)[::-1][:4]
        top4_names = df.iloc[top4_idx]["Model"].tolist()
        M = df.iloc[top4_idx][["CPU", "Graphics", "Portability", "Battery"]].to_numpy(dtype=float).T
        b_vec = np.array([u[0], u[1], u[3], u[4]], dtype=float)

        det_M = float(np.linalg.det(M))
        rank_M = int(np.linalg.matrix_rank(M))

        m1, m2, m3 = st.columns(3)
        m1.metric("6. Determinant det(M)", f"{det_M:.2f}")
        m2.metric("9. Matrix Rank(M)", f"{rank_M} / 4")
        m3.metric("8. Inverse Status (M⁻¹)", "Invertible (det ≠ 0)" if not np.isclose(det_M, 0) else "Singular")

        c_mat, c_inv = st.columns(2)
        with c_mat:
            st.write("**Coefficient Matrix 4×4 (M):**")
            st.dataframe(pd.DataFrame(M, columns=top4_names, index=["CPU", "Graphics", "Portability", "Battery"]))

        if not np.isclose(det_M, 0):
            M_inv = np.linalg.inv(M)
            x_sol = np.linalg.solve(M, b_vec)

            with c_inv:
                st.write("**8. Inverse Matrix (M⁻¹):**")
                st.dataframe(pd.DataFrame(np.round(M_inv, 4), index=top4_names, columns=["CPU", "Graphics", "Portability", "Battery"]))

            st.write(r"**7. Linear System Solution ($M\mathbf{x} = \mathbf{b} \implies \mathbf{x} = M^{-1}\mathbf{b}$):**")
            sol_df = pd.DataFrame({
                "Top Candidate Laptop": top4_names,
                "Linear Combination Weight (xᵢ)": np.round(x_sol, 4)
            })
            st.dataframe(sol_df, use_container_width=True)
        else:
            st.warning("Matrix determinant is zero (singular), so a unique inverse M⁻¹ does not exist.")

    with tab_c:
        st.subheader(r"10. Eigenvalues & Eigenvectors ($C\mathbf{v} = \lambda\mathbf{v}$)")
        st.write(r"Spectral decomposition of the $8 \times 8$ covariance matrix $C$ extracts the principal axes of hardware variation across the laptop market (PCA).")

        A_centered = A - np.mean(A, axis=0)
        cov_matrix = np.cov(A_centered, rowvar=False)
        eigvals, eigvecs = np.linalg.eigh(cov_matrix)

        order = np.argsort(eigvals)[::-1]
        eigvals = eigvals[order]
        eigvecs = eigvecs[:, order]
        var_ratio = (eigvals / np.sum(eigvals)) * 100

        e_col1, e_col2 = st.columns([1, 1.3])
        with e_col1:
            eig_table = pd.DataFrame({
                "Component": [f"λ{i+1}" for i in range(8)],
                "Eigenvalue (λ)": np.round(eigvals, 3),
                "Explained Variance (%)": np.round(var_ratio, 1)
            })
            st.write("**Eigenvalue Spectrum:**")
            st.dataframe(eig_table, use_container_width=True)

            st.write("**Dominant Eigenvector v₁ (PC1):**")
            v1_df = pd.DataFrame({
                "Dimension": FEATURE_COLS,
                "Weight v₁": np.round(eigvecs[:, 0], 4)
            })
            st.dataframe(v1_df, use_container_width=True)

        with e_col2:
            proj_laptops = A_centered @ eigvecs[:, :2]
            proj_user = (u - np.mean(A, axis=0)) @ eigvecs[:, :2]

            fig_pca = go.Figure()
            fig_pca.add_trace(go.Scatter(
                x=proj_laptops[:, 0], y=proj_laptops[:, 1],
                mode="markers+text", text=df["Model"],
                textposition="top center", name="Laptop Catalog",
                marker=dict(size=10, color="#2563EB", line=dict(width=1.5, color="#FFFFFF"))
            ))
            fig_pca.add_trace(go.Scatter(
                x=[proj_user[0]], y=[proj_user[1]],
                mode="markers+text", text=["User Target (u)"],
                textposition="bottom center", name="User Target (u)",
                marker=dict(size=15, color="#0D9488", symbol="star", line=dict(width=1.5, color="#FFFFFF"))
            ))
            fig_pca.update_layout(
                title=f"Laptop Market Map on Eigenvector Plane (PC1: {var_ratio[0]:.1f}%, PC2: {var_ratio[1]:.1f}%)",
                paper_bgcolor="#FFFFFF", plot_bgcolor="#F8FAFC",
                font=dict(family="Inter", color="#0F172A"),
                xaxis=dict(title="Eigenvector 1 (v₁)", gridcolor="#E2E8F0"),
                yaxis=dict(title="Eigenvector 2 (v₂)", gridcolor="#E2E8F0"),
                height=470
            )
            st.plotly_chart(fig_pca, use_container_width=True)

# ==============================================================================
# PAGE 4: 2D MATRIX IMAGE TRANSFORMATION STUDIO (UPGRADED INTERACTIVE LAB)
# ==============================================================================
elif st.session_state.active_page == "transform":
    st.markdown("""
    <div class="hero-box">
        <div class="hero-pill">MENU 04 // 2D LINEAR & AFFINE MATRIX STUDIO</div>
        <h1 class="hero-title">2D Matrix Image Transformation Lab</h1>
        <p class="hero-desc">Upload any photo, adjust the 5 fundamental 2D matrix operations (Translation, Scaling, Rotation, Shearing, Reflection), and inspect every 3×3 transformation matrix in real time.</p>
    </div>
    """, unsafe_allow_html=True)

    # Initialize session state defaults cleanly
    tr_defaults = {
        "tr_tx": 0, "tr_ty": 0,
        "tr_sx": 1.0, "tr_sy": 1.0,
        "tr_rot": 0,
        "tr_shx": 0.0, "tr_shy": 0.0,
        "tr_ref": "None (Identity Matrix)"
    }
    for k, v in tr_defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

    def apply_tr_preset(tx_v, ty_v, sx_v, sy_v, rot_v, shx_v, shy_v, ref_v):
        st.session_state["tr_tx"] = tx_v
        st.session_state["tr_ty"] = ty_v
        st.session_state["tr_sx"] = sx_v
        st.session_state["tr_sy"] = sy_v
        st.session_state["tr_rot"] = rot_v
        st.session_state["tr_shx"] = shx_v
        st.session_state["tr_shy"] = shy_v
        st.session_state["tr_ref"] = ref_v
        st.rerun()

    # Top Upload + Quick Demo Presets
    up_col, preset_col = st.columns([1.2, 2.2])
    with up_col:
        uploaded_img = st.file_uploader(
            "📤 Upload Photo (JPG, PNG, WEBP):",
            type=["jpg", "jpeg", "png", "webp"]
        )
    with preset_col:
        st.markdown("**⚡ One-Click Matrix Presets (For Quick Demo):**")
        pr1, pr2, pr3 = st.columns(3)
        if pr1.button("🔄 Reset Identity", use_container_width=True):
            apply_tr_preset(0, 0, 1.0, 1.0, 0, 0.0, 0.0, "None (Identity Matrix)")
        if pr2.button("🧭 Rotate 45°", use_container_width=True):
            apply_tr_preset(0, 0, 0.85, 0.85, 45, 0.0, 0.0, "None (Identity Matrix)")
        if pr3.button("🪞 Horizontal Mirror", use_container_width=True):
            apply_tr_preset(0, 0, 1.0, 1.0, 0, 0.0, 0.0, "Horizontal Flip (Reflect across Y-axis)")

        pr4, pr5, pr6 = st.columns(3)
        if pr4.button("📐 Shear Slant", use_container_width=True):
            apply_tr_preset(0, 0, 0.85, 0.85, 0, 0.35, 0.0, "None (Identity Matrix)")
        if pr5.button("🔍 Zoom & Shift", use_container_width=True):
            apply_tr_preset(45, -30, 1.30, 1.30, 0, 0.0, 0.0, "None (Identity Matrix)")
        if pr6.button("🌀 5-Matrix Combo", use_container_width=True):
            apply_tr_preset(25, -15, 0.80, 0.80, 25, 0.20, 0.0, "Horizontal Flip (Reflect across Y-axis)")

    if uploaded_img is not None:
        src_img = Image.open(uploaded_img).convert("RGB")
        max_dim = 700
        if max(src_img.size) > max_dim:
            src_img.thumbnail((max_dim, max_dim))
    else:
        src_img = generate_sample_grid_image()

    w, h = src_img.size
    cx, cy = w / 2.0, h / 2.0

    st.markdown("---")
    st.subheader("01 · Configure the 5 Matrix Operations & View Individual 3×3 Matrices")

    # Row 1: 3 Cards (Translation, Scaling, Rotation)
    row1_c1, row1_c2, row1_c3 = st.columns(3)

    with row1_c1:
        st.markdown("""
        <div class="op-card-header" style="border-left: 4px solid #2563EB;">
            <span class="op-badge" style="background:#DBEAFE; color:#1D4ED8;">01 · TRANSLATION</span>
            <div class="op-title">Position Shift (tₓ, tᵧ)</div>
            <div class="op-sub">Adds offset vector to pixel coordinates</div>
        </div>
        """, unsafe_allow_html=True)
        tx = st.slider("Shift X (tₓ pixels)", -200, 200, step=5, key="tr_tx")
        ty = st.slider("Shift Y (tᵧ pixels)", -200, 200, step=5, key="tr_ty")
        st.latex(rf"T_{{\text{{trans}}}} = \begin{{bmatrix}} 1 & 0 & {tx} \\ 0 & 1 & {ty} \\ 0 & 0 & 1 \end{{bmatrix}}")

    with row1_c2:
        st.markdown("""
        <div class="op-card-header" style="border-left: 4px solid #0D9488;">
            <span class="op-badge" style="background:#CCFBF1; color:#0F766E;">02 · SCALING</span>
            <div class="op-title">Resize Factors (sₓ, sᵧ)</div>
            <div class="op-sub">Stretches or shrinks axes proportionally</div>
        </div>
        """, unsafe_allow_html=True)
        sx = st.slider("Scale X (sₓ)", 0.2, 2.5, step=0.05, key="tr_sx")
        sy = st.slider("Scale Y (sᵧ)", 0.2, 2.5, step=0.05, key="tr_sy")
        st.latex(rf"T_{{\text{{scale}}}} = \begin{{bmatrix}} {sx:.2f} & 0 & 0 \\ 0 & {sy:.2f} & 0 \\ 0 & 0 & 1 \end{{bmatrix}}")

    with row1_c3:
        st.markdown("""
        <div class="op-card-header" style="border-left: 4px solid #4F46E5;">
            <span class="op-badge" style="background:#E0E7FF; color:#4338CA;">03 · ROTATION</span>
            <div class="op-title">Angle Rotation (θ°)</div>
            <div class="op-sub">Rotates image around center via cos θ & sin θ</div>
        </div>
        """, unsafe_allow_html=True)
        angle_deg = st.slider("Rotation Angle θ (°)", -180, 180, step=5, key="tr_rot")
        theta_rad = np.radians(angle_deg)
        cos_a = float(np.cos(theta_rad))
        sin_a = float(np.sin(theta_rad))
        neg_sin_a = -sin_a if not np.isclose(sin_a, 0.0) else 0.0
        st.latex(rf"T_{{\text{{rot}}}} = \begin{{bmatrix}} {cos_a:.3f} & {neg_sin_a:.3f} & 0 \\ {sin_a:.3f} & {cos_a:.3f} & 0 \\ 0 & 0 & 1 \end{{bmatrix}}")

    # Row 2: 2 Cards (Shearing, Reflection)
    row2_c1, row2_c2 = st.columns(2)

    with row2_c1:
        st.markdown("""
        <div class="op-card-header" style="border-left: 4px solid #0284C7;">
            <span class="op-badge" style="background:#E0F2FE; color:#0369A1;">04 · SHEARING</span>
            <div class="op-title">Slant Distortion (shₓ, shᵧ)</div>
            <div class="op-sub">Tilts horizontal and vertical edges linearly</div>
        </div>
        """, unsafe_allow_html=True)
        sh_s1, sh_s2 = st.columns(2)
        with sh_s1:
            shx = st.slider("Horizontal Shear (shₓ)", -1.0, 1.0, step=0.05, key="tr_shx")
        with sh_s2:
            shy = st.slider("Vertical Shear (shᵧ)", -1.0, 1.0, step=0.05, key="tr_shy")
        st.latex(rf"T_{{\text{{shear}}}} = \begin{{bmatrix}} 1 & {shx:.2f} & 0 \\ {shy:.2f} & 1 & 0 \\ 0 & 0 & 1 \end{{bmatrix}}")

    with row2_c2:
        st.markdown("""
        <div class="op-card-header" style="border-left: 4px solid #7C3AED;">
            <span class="op-badge" style="background:#EDE9FE; color:#6D28D9;">05 · REFLECTION</span>
            <div class="op-title">Axis Mirroring (rₓ, rᵧ)</div>
            <div class="op-sub">Flips image orientation using negative diagonal entries</div>
        </div>
        """, unsafe_allow_html=True)
        ref_mode = st.selectbox(
            "Reflection Axis:",
            [
                "None (Identity Matrix)",
                "Horizontal Flip (Reflect across Y-axis)",
                "Vertical Flip (Reflect across X-axis)",
                "Both Axes (Reflect through Origin)"
            ],
            key="tr_ref"
        )
        rx, ry = 1.0, 1.0
        if "Horizontal" in ref_mode:
            rx = -1.0
        elif "Vertical" in ref_mode:
            ry = -1.0
        elif "Both" in ref_mode:
            rx, ry = -1.0, -1.0
        st.latex(rf"T_{{\text{{ref}}}} = \begin{{bmatrix}} {int(rx)} & 0 & 0 \\ 0 & {int(ry)} & 0 \\ 0 & 0 & 1 \end{{bmatrix}}")

    # Assemble 3x3 Homogeneous Matrices
    T_ref = np.array([[rx, 0.0, 0.0], [0.0, ry, 0.0], [0.0, 0.0, 1.0]])
    T_scale = np.array([[sx, 0.0, 0.0], [0.0, sy, 0.0], [0.0, 0.0, 1.0]])
    T_shear = np.array([[1.0, shx, 0.0], [shy, 1.0, 0.0], [0.0, 0.0, 1.0]])
    T_rot = np.array([[cos_a, -sin_a, 0.0], [sin_a, cos_a, 0.0], [0.0, 0.0, 1.0]])
    T_trans = np.array([[1.0, 0.0, float(tx)], [0.0, 1.0, float(ty)], [0.0, 0.0, 1.0]])

    # Composite Matrix: T = T_trans @ T_rot @ T_shear @ T_scale @ T_ref
    T_center = T_trans @ T_rot @ T_shear @ T_scale @ T_ref
    det_T = float(np.linalg.det(T_center[:2, :2]))

    # Pixel-space mapping around image center (cx, cy)
    C_to_origin = np.array([[1.0, 0.0, -cx], [0.0, 1.0, -cy], [0.0, 0.0, 1.0]])
    C_from_origin = np.array([[1.0, 0.0, cx], [0.0, 1.0, cy], [0.0, 0.0, 1.0]])
    M_pixel = C_from_origin @ T_center @ C_to_origin

    # ==========================================================================
    # SECTION 02: LIVE IMAGE PREVIEW + GEOMETRIC BASIS VECTOR GRID
    # ==========================================================================
    st.markdown("---")
    st.subheader("02 · Live Image Preview & Geometric Basis Vector Effect")

    vis_c1, vis_c2, vis_c3 = st.columns([1.15, 1.15, 1.1])

    with vis_c1:
        st.markdown("**🖼️ Original Image**")
        st.image(src_img, use_container_width=True)
        st.caption(f"Resolution: {w} × {h} px")

    with vis_c2:
        st.markdown("**✨ Transformed Image**")
        if np.isclose(det_T, 0):
            st.error("Singular matrix (det = 0). Increase scaling so the image stays invertible.")
        else:
            M_inv = np.linalg.inv(M_pixel)
            coeffs = (M_inv[0, 0], M_inv[0, 1], M_inv[0, 2], M_inv[1, 0], M_inv[1, 1], M_inv[1, 2])
            out_img = src_img.transform(
                (w, h),
                Image.AFFINE,
                coeffs,
                resample=Image.BICUBIC,
                fillcolor=(241, 245, 249)
            )
            st.image(out_img, use_container_width=True)

            buf = io.BytesIO()
            out_img.save(buf, format="PNG")
            st.download_button(
                label="⬇️ Download Result (PNG)",
                data=buf.getvalue(),
                file_name="transformed_matrix_image.png",
                mime="image/png",
                use_container_width=True
            )

    with vis_c3:
        st.markdown("**📐 Unit Square & Basis Vectors (î, ĵ)**")
        L2 = T_center[:2, :2]
        # Note: screen Y goes down, flip Y sign in Cartesian plot so rotation angle matches visual intuition
        L_cart = np.array([[L2[0, 0], -L2[0, 1]], [-L2[1, 0], L2[1, 1]]])
        sq_orig = np.array([[0, 1, 1, 0, 0], [0, 0, 1, 1, 0]], dtype=float)
        sq_trans = L_cart @ sq_orig

        e1_t = L_cart @ np.array([1.0, 0.0])
        e2_t = L_cart @ np.array([0.0, 1.0])

        fig_basis = go.Figure()
        fig_basis.add_trace(go.Scatter(
            x=sq_orig[0], y=sq_orig[1], mode="lines",
            name="Original Unit Square",
            line=dict(color="#94A3B8", width=2, dash="dash")
        ))
        fig_basis.add_trace(go.Scatter(
            x=sq_trans[0], y=sq_trans[1], mode="lines+markers",
            fill="toself", fillcolor="rgba(37, 99, 235, 0.14)",
            name="Transformed Area",
            line=dict(color="#2563EB", width=2.5),
            marker=dict(size=5, color="#2563EB")
        ))
        fig_basis.add_trace(go.Scatter(
            x=[0, e1_t[0]], y=[0, e1_t[1]], mode="lines+markers+text",
            text=["", "î'"], textposition="top right",
            name="Basis î' (Col 1)",
            line=dict(color="#1D4ED8", width=4),
            marker=dict(size=7, color="#1D4ED8")
        ))
        fig_basis.add_trace(go.Scatter(
            x=[0, e2_t[0]], y=[0, e2_t[1]], mode="lines+markers+text",
            text=["", "ĵ'"], textposition="top left",
            name="Basis ĵ' (Col 2)",
            line=dict(color="#0D9488", width=4),
            marker=dict(size=7, color="#0D9488")
        ))
        fig_basis.update_layout(
            paper_bgcolor="#FFFFFF", plot_bgcolor="#F8FAFC",
            font=dict(family="Inter", size=11, color="#0F172A"),
            xaxis=dict(range=[-2.6, 2.6], zeroline=True, zerolinecolor="#CBD5E1", gridcolor="#E2E8F0"),
            yaxis=dict(range=[-2.6, 2.6], zeroline=True, zerolinecolor="#CBD5E1", gridcolor="#E2E8F0", scaleanchor="x", scaleratio=1),
            margin=dict(l=10, r=10, t=10, b=10),
            height=295,
            showlegend=True,
            legend=dict(orientation="h", yanchor="bottom", y=-0.32, xanchor="center", x=0.5)
        )
        st.plotly_chart(fig_basis, use_container_width=True)

    # ==========================================================================
    # SECTION 03: COMPLETE COMPOSITE MATRIX, INVERSE MATRIX & POINT CALCULATOR
    # ==========================================================================
    st.markdown("---")
    st.subheader("03 · Composite 3×3 Matrix, Determinant & Inverse Mapping")

    st.markdown("""
    <div class="matrix-box">
        <div style="font-family:'JetBrains Mono',monospace; font-size:0.78rem; font-weight:700; color:#1D4ED8; margin-bottom:0.35rem;">
            MATRIX MULTIPLICATION CHAIN (RIGHT-TO-LEFT ORDER)
        </div>
        <div style="font-size:0.9rem; color:#475569;">
            All 5 operations are combined into a single 3×3 homogeneous transformation matrix:
            <b>T = T<sub>trans</sub> · T<sub>rot</sub> · T<sub>shear</sub> · T<sub>scale</sub> · T<sub>ref</sub></b>
        </div>
    </div>
    """, unsafe_allow_html=True)

    m_col1, m_col2 = st.columns([1.35, 1])

    with m_col1:
        st.markdown("**Composite Transformation Equation ($T$):**")
        st.latex(
            rf"\begin{{bmatrix}} x' \\ y' \\ 1 \end{{bmatrix}} = "
            rf"\begin{{bmatrix}} {T_center[0,0]:.3f} & {T_center[0,1]:.3f} & {T_center[0,2]:.1f} \\ "
            rf"{T_center[1,0]:.3f} & {T_center[1,1]:.3f} & {T_center[1,2]:.1f} \\ "
            rf"0 & 0 & 1 \end{{bmatrix}} "
            rf"\begin{{bmatrix}} x \\ y \\ 1 \end{{bmatrix}}"
        )

        st.markdown("**Inverse Transformation Matrix ($T^{-1}$) for Backward Pixel Mapping:**")
        if not np.isclose(det_T, 0):
            T_center_inv = np.linalg.inv(T_center)
            st.latex(
                rf"T^{{-1}} = \begin{{bmatrix}} {T_center_inv[0,0]:.3f} & {T_center_inv[0,1]:.3f} & {T_center_inv[0,2]:.1f} \\ "
                rf"{T_center_inv[1,0]:.3f} & {T_center_inv[1,1]:.3f} & {T_center_inv[1,2]:.1f} \\ "
                rf"0 & 0 & 1 \end{{bmatrix}}"
            )
        else:
            st.warning("Matrix is singular (det = 0), so T⁻¹ does not exist.")

    with m_col2:
        st.metric("Determinant det(T₂ₓ₂) — Area Scale Factor", f"{det_T:.3f}")
        if det_T > 0:
            st.info(f"Orientation preserved (det > 0). Area scales by **{abs(det_T):.2f}×**.")
        elif det_T < 0:
            st.warning(f"Orientation flipped by reflection (det < 0). Area scales by **{abs(det_T):.2f}×**.")
        else:
            st.error("Area collapsed to zero (det = 0).")

        st.markdown("**🎯 Test Coordinate Mapping $(x, y) \\mapsto (x', y')$:**")
        pt_c1, pt_c2 = st.columns(2)
        with pt_c1:
            px = st.number_input("Input x", value=100, step=10, key="probe_x")
        with pt_c2:
            py = st.number_input("Input y", value=50, step=10, key="probe_y")

        pt_out = T_center @ np.array([float(px), float(py), 1.0])
        st.success(f"Output Coordinate: **(x', y') = ({pt_out[0]:.2f}, {pt_out[1]:.2f})**")
