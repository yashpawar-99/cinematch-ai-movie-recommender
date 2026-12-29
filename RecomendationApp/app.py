import os
import pickle
import streamlit as st
import pandas as pd

# -----------------------------------------------------------------------------
# 1. Page Config (Must be the first Streamlit command)
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="CineMatch AI — Movie Recommender",
    page_icon="✦",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# -----------------------------------------------------------------------------
# 2. Custom CSS (Linear / Vercel / OpenAI Dark Minimalist Theme)
# -----------------------------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    :root {
        --bg-base: #09090b;
        --bg-surface: rgba(24, 24, 27, 0.72);
        --bg-surface-hover: rgba(39, 39, 42, 0.85);
        --border-subtle: rgba(255, 255, 255, 0.08);
        --text-primary: #f4f4f5;
        --text-secondary: #a1a1aa;
        --text-muted: #71717a;
        --accent-grad: linear-gradient(135deg, #c4b5fd 0%, #818cf8 50%, #38bdf8 100%);
        --status-ok: #10b981;
        --status-err: #ef4444;
    }

    /* Hide default Streamlit header, footer, sidebar, and menu */
    #MainMenu, footer, header, [data-testid="stSidebar"] { display: none !important; }

    /* Background & Typography */
    .stApp {
        background-color: var(--bg-base);
        background-image:
            radial-gradient(ellipse 80% 50% at 50% -20%, rgba(99, 102, 241, 0.16), transparent),
            radial-gradient(ellipse 60% 40% at 85% 15%, rgba(56, 189, 248, 0.08), transparent);
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        color: var(--text-primary);
    }

    .block-container {
        max-width: 780px !important;
        padding-top: 2rem !important;
        padding-bottom: 3rem !important;
    }

    /* Header */
    .app-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding-bottom: 18px;
        border-bottom: 1px solid var(--border-subtle);
        margin-bottom: 36px;
    }

    .brand {
        display: flex;
        align-items: center;
        gap: 10px;
        font-weight: 600;
        font-size: 15px;
        letter-spacing: -0.02em;
        color: var(--text-primary);
    }

    .brand-mark {
        width: 26px;
        height: 26px;
        border-radius: 7px;
        background: var(--accent-grad);
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-size: 13px;
        color: #09090b;
        font-weight: 700;
    }

    .status-pill {
        display: inline-flex;
        align-items: center;
        gap: 7px;
        font-size: 12px;
        font-weight: 500;
        color: var(--text-secondary);
        background: rgba(255, 255, 255, 0.04);
        border: 1px solid var(--border-subtle);
        padding: 5px 12px;
        border-radius: 999px;
    }

    .status-dot {
        width: 7px;
        height: 7px;
        border-radius: 50%;
        background: var(--status-ok);
        box-shadow: 0 0 8px var(--status-ok);
    }

    .status-dot.offline {
        background: var(--status-err);
        box-shadow: 0 0 8px var(--status-err);
    }

    /* Hero */
    .hero {
        text-align: center;
        margin-bottom: 32px;
    }

    .hero h1 {
        font-size: 38px;
        font-weight: 700;
        letter-spacing: -0.04em;
        line-height: 1.15;
        margin: 0 0 10px 0;
        background: linear-gradient(180deg, #ffffff 0%, #a1a1aa 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    .hero p {
        font-size: 15px;
        color: var(--text-secondary);
        max-width: 520px;
        margin: 0 auto;
        line-height: 1.6;
    }

    /* Input Glass Container */
    [data-testid="stVerticalBlockBorderWrapper"] {
        background: var(--bg-surface) !important;
        border: 1px solid var(--border-subtle) !important;
        border-radius: 16px !important;
        padding: 8px 12px !important;
        backdrop-filter: blur(16px);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.35);
    }

    /* Selectbox Label & Input */
    label[data-testid="stWidgetLabel"] p {
        color: var(--text-secondary) !important;
        font-size: 12px !important;
        font-weight: 500 !important;
        text-transform: uppercase !important;
        letter-spacing: 0.06em !important;
    }

    div[data-baseweb="select"] > div {
        background-color: rgba(9, 9, 11, 0.85) !important;
        border: 1px solid var(--border-subtle) !important;
        border-radius: 10px !important;
        color: var(--text-primary) !important;
    }

    div[data-baseweb="select"] > div:focus-within {
        border-color: rgba(167, 139, 250, 0.55) !important;
    }

    /* Buttons */
    div.stButton > button[kind="primary"] {
        background: #f4f4f5 !important;
        color: #09090b !important;
        border: none !important;
        border-radius: 10px !important;
        font-weight: 600 !important;
        font-size: 14px !important;
        height: 42px !important;
        transition: all 0.2s ease !important;
    }

    div.stButton > button[kind="primary"]:hover {
        background: #e4e4e7 !important;
        transform: translateY(-1px);
    }

    div.stButton > button[kind="secondary"] {
        background: rgba(255, 255, 255, 0.04) !important;
        color: var(--text-secondary) !important;
        border: 1px solid var(--border-subtle) !important;
        border-radius: 10px !important;
        font-weight: 500 !important;
        font-size: 14px !important;
        height: 42px !important;
    }

    div.stButton > button[kind="secondary"]:hover {
        background: rgba(255, 255, 255, 0.08) !important;
        color: var(--text-primary) !important;
    }

    /* Results Cards */
    .results-header {
        display: flex;
        align-items: baseline;
        gap: 8px;
        margin: 24px 0 14px 0;
        font-size: 13px;
    }
    .results-label { color: var(--text-muted); }
    .results-query { color: var(--text-primary); font-weight: 600; }

    .result-card {
        display: flex;
        justify-content: space-between;
        align-items: center;
        background: var(--bg-surface);
        border: 1px solid var(--border-subtle);
        border-radius: 12px;
        padding: 15px 18px;
        margin-bottom: 10px;
        transition: all 0.2s ease;
    }

    .result-card:hover {
        background: var(--bg-surface-hover);
        border-color: rgba(255, 255, 255, 0.16);
        transform: translateY(-1px);
    }

    .card-left { display: flex; align-items: center; gap: 14px; }

    .rank-badge {
        font-size: 12px;
        font-weight: 600;
        color: #c4b5fd;
        background: rgba(129, 140, 248, 0.12);
        border: 1px solid rgba(129, 140, 248, 0.22);
        width: 30px;
        height: 30px;
        border-radius: 8px;
        display: flex;
        align-items: center;
        justify-content: center;
    }

    .movie-title { font-size: 15px; font-weight: 600; color: var(--text-primary); margin-bottom: 2px; }
    .movie-sub { font-size: 12px; color: var(--text-muted); }

    .card-right { display: flex; flex-direction: column; align-items: flex-end; min-width: 88px; }
    .score-value { font-size: 14px; font-weight: 600; color: #e4e4e7; margin-bottom: 6px; }
    .score-bar-bg { width: 84px; height: 4px; background: rgba(255,255,255,0.08); border-radius: 999px; overflow: hidden; }
    .score-bar-fill { height: 100%; background: var(--accent-grad); border-radius: 999px; }

    /* Empty & Error States */
    .empty-state {
        border: 1px dashed rgba(255, 255, 255, 0.12);
        border-radius: 14px;
        padding: 36px 24px;
        text-align: center;
        margin-top: 20px;
        background: rgba(255, 255, 255, 0.015);
    }
    .empty-icon { font-size: 20px; color: #818cf8; margin-bottom: 8px; }
    .empty-title { font-size: 14px; font-weight: 600; color: var(--text-primary); margin-bottom: 4px; }
    .empty-sub { font-size: 13px; color: var(--text-muted); }

    .error-card {
        display: flex;
        align-items: center;
        gap: 10px;
        background: rgba(239, 68, 68, 0.08);
        border: 1px solid rgba(239, 68, 68, 0.25);
        color: #fca5a5;
        padding: 14px 18px;
        border-radius: 10px;
        font-size: 13px;
        margin-top: 20px;
    }

    /* Footer */
    .app-footer {
        margin-top: 44px;
        padding-top: 18px;
        border-top: 1px solid var(--border-subtle);
        display: flex;
        justify-content: space-between;
        font-size: 12px;
        color: var(--text-muted);
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# -----------------------------------------------------------------------------
# 3. Cached Model & Artifact Loading
# -----------------------------------------------------------------------------
MOVIES_PATH = "moives.pikle"
SIMILARITY_PATH = "similarity.pkl"


@st.cache_resource(show_spinner=False)
def load_artifacts():
    if not os.path.exists(MOVIES_PATH):
        raise FileNotFoundError(f"'{MOVIES_PATH}' not found in the current directory.")
    if not os.path.exists(SIMILARITY_PATH):
        raise FileNotFoundError(f"'{SIMILARITY_PATH}' not found. Save your similarity matrix first.")

    with open(MOVIES_PATH, "rb") as f:
        df = pickle.load(f).reset_index(drop=True)
    with open(SIMILARITY_PATH, "rb") as f:
        sim = pickle.load(f)

    titles = sorted(df["title"].dropna().unique().tolist())
    return df, sim, titles


movies_df = None
similarity_matrix = None
movie_titles = []
model_ready = False
load_error = None

try:
    movies_df, similarity_matrix, movie_titles = load_artifacts()
    model_ready = True
except Exception as e:
    load_error = str(e)


# -----------------------------------------------------------------------------
# 4. Recommendation Logic
# -----------------------------------------------------------------------------
def get_recommendations(selected_movie: str, top_k: int = 5):
    query = selected_movie.strip().lower()
    matches = movies_df[movies_df["title"].str.lower() == query]
    if matches.empty:
        return []

    idx = matches.index[0]
    distances = similarity_matrix[idx]
    ranked = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1 : top_k + 1]

    results = []
    for m_idx, score in ranked:
        results.append({
            "title": str(movies_df.iloc[m_idx]["title"]).title(),
            "score": round(float(score) * 100, 1),
        })
    return results


# Session state for Reset button
if "selected_movie" not in st.session_state:
    st.session_state.selected_movie = None
if "show_results" not in st.session_state:
    st.session_state.show_results = False


def reset_app():
    st.session_state.selected_movie = None
    st.session_state.show_results = False


# -----------------------------------------------------------------------------
# 5. Single-Page UI Layout
# -----------------------------------------------------------------------------
status_dot_cls = "status-dot" if model_ready else "status-dot offline"
status_text = f"Model Ready • {len(movie_titles):,} Titles" if model_ready else "Model Offline"

# Header
st.markdown(
    f"""
    <div class="app-header">
        <div class="brand">
            <span class="brand-mark">C</span>
            <span>CineMatch AI</span>
        </div>
        <div class="status-pill">
            <span class="{status_dot_cls}"></span>
            <span>{status_text}</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Hero Section
st.markdown(
    """
    <div class="hero">
        <h1>Intelligent Film Discovery</h1>
        <p>Content-based movie recommendations powered by NLP vectorization and cosine similarity over the TMDB 5000 corpus.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# Model Input Section
with st.container(border=True):
    selected = st.selectbox(
        "Select or Search a Movie",
        options=movie_titles if model_ready else [],
        index=None,
        placeholder="Type a movie title (e.g., Spider-Man 3, The Dark Knight Rises)...",
        key="selected_movie",
        disabled=not model_ready,
    )

    col_pred, col_reset = st.columns([4, 1])
    with col_pred:
        if st.button("Recommend", type="primary", use_container_width=True, disabled=not model_ready):
            st.session_state.show_results = True
    with col_reset:
        st.button("Reset", type="secondary", use_container_width=True, on_click=reset_app)

# Prediction Results Section
if not model_ready:
    st.markdown(
        f'<div class="error-card"><strong>Model unavailable:</strong> {load_error}</div>',
        unsafe_allow_html=True,
    )
elif st.session_state.show_results:
    if not st.session_state.selected_movie:
        st.markdown(
            '<div class="error-card">Please select a movie title before clicking Recommend.</div>',
            unsafe_allow_html=True,
        )
    else:
        recs = get_recommendations(st.session_state.selected_movie, top_k=5)
        st.markdown(
            f"""
            <div class="results-header">
                <span class="results-label">Top {len(recs)} Recommendations for</span>
                <span class="results-query">“{st.session_state.selected_movie.title()}”</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
        for rank, item in enumerate(recs, start=1):
            bar_width = min(item["score"], 100)
            st.markdown(
                f"""
                <div class="result-card">
                    <div class="card-left">
                        <div class="rank-badge">0{rank}</div>
                        <div>
                            <div class="movie-title">{item["title"]}</div>
                            <div class="movie-sub">Content-Based Match • Cosine Similarity</div>
                        </div>
                    </div>
                    <div class="card-right">
                        <div class="score-value">{item["score"]}%</div>
                        <div class="score-bar-bg">
                            <div class="score-bar-fill" style="width: {bar_width}%;"></div>
                        </div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
else:
    st.markdown(
        """
        <div class="empty-state">
            <div class="empty-icon">✦</div>
            <div class="empty-title">Ready to discover your next watch</div>
            <div class="empty-sub">Select a movie title above and hit <strong>Recommend</strong> to compute the top 5 content matches.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# Minimal Footer
st.markdown(
    """
    <div class="app-footer">
        <span>Python • Scikit-Learn • Cosine Similarity • Streamlit</span>
        <span>© 2026 CineMatch AI</span>
    </div>
    """,
    unsafe_allow_html=True,
)