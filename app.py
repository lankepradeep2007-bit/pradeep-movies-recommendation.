
import streamlit as st
import requests
import os

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="LANKE PRADEEP MOVIES",
    page_icon="🎬",
    layout="wide"
)

BASE_URL = "https://api.themoviedb.org/3"
IMAGE_URL = "https://image.tmdb.org/t/p/w500"

# ==========================================
# TMDB API KEY
# ==========================================

try:
    API_KEY = st.secrets["TMDB_API_KEY"]
except Exception:
    API_KEY = os.environ.get("TMDB_API_KEY", "")

# ==========================================
# HERO LIST
# ==========================================

HEROES = {
    "Telugu": [
        "Prabhas", "Allu Arjun", "Jr NTR",
        "Ram Charan", "Mahesh Babu", "Pawan Kalyan",
        "Chiranjeevi", "Nani", "Vijay Deverakonda",
        "Ravi Teja", "Nagarjuna", "Venkatesh",
        "Ram Pothineni", "Naga Chaitanya", "Balakrishna"
    ],
    "Hindi": [
        "Shah Rukh Khan", "Salman Khan", "Aamir Khan",
        "Hrithik Roshan", "Akshay Kumar", "Ranbir Kapoor",
        "Ranveer Singh", "Ajay Devgn", "Varun Dhawan",
        "Tiger Shroff", "Kartik Aaryan", "Shahid Kapoor",
        "Saif Ali Khan", "Sanjay Dutt"
    ]
}

LANG_CODES = {
    "Telugu": "te",
    "Hindi": "hi"
}

# ==========================================
# CINEMATIC LUXURY THEME
# ==========================================

st.markdown("""
<style>

/* MAIN BACKGROUND */

.stApp {
    background:
        radial-gradient(ellipse at 50% 0%, #49106f 0%, transparent 38%),
        radial-gradient(ellipse at 100% 55%, #21104c 0%, transparent 40%),
        linear-gradient(145deg, #080516, #100923 55%, #050817);
    color: #ffffff;
}

.block-container {
    max-width: 1500px;
    padding: 12px 18px 30px;
}

/* HEADER */

.luxury-header {
    position: relative;
    overflow: hidden;
    text-align: center;
    padding: 27px 12px 23px;
    border: 2px solid #e6a72d;
    border-radius: 19px;
    background:
        radial-gradient(ellipse at 50% 100%, #6922a1 0%, transparent 55%),
        linear-gradient(100deg, #100624, #31105c, #100624);
    box-shadow:
        0 0 16px #8c39ff,
        inset 0 0 30px rgba(255, 183, 54, 0.12);
    margin-bottom: 17px;
}

.header-decoration {
    font-size: 29px;
    margin-bottom: 4px;
}

.brand-title {
    color: #ffd15b;
    font-size: clamp(28px, 5vw, 60px);
    line-height: 1.15;
    font-weight: 1000;
    letter-spacing: 1px;
    text-shadow:
        0 2px 2px #5b2b00,
        0 0 16px #ffb52e;
    margin: 0;
}

.brand-subtitle {
    color: #ffffff;
    font-size: clamp(10px, 2vw, 17px);
    font-weight: 800;
    letter-spacing: 2px;
    margin-top: 9px;
}

/* CINEMA BANNERS */

.cinema-banner {
    min-height: 125px;
    padding: 20px 12px;
    border-radius: 18px;
    text-align: center;
    border: 2px solid #b75cff;
    box-shadow:
        0 0 12px rgba(175, 65, 255, 0.55),
        inset 0 0 25px rgba(255,255,255,0.05);
    margin: 5px 0 18px;
}

.telugu-banner {
    background:
        radial-gradient(circle at 15% 50%, #a74c18, transparent 45%),
        linear-gradient(110deg, #37104f, #190b38, #7a2c16);
}

.hindi-banner {
    background:
        radial-gradient(circle at 85% 50%, #287bc0, transparent 45%),
        linear-gradient(110deg, #10264c, #101038, #174c82);
}

.banner-icon {
    font-size: 30px;
}

.cinema-banner h2 {
    color: #ffd34f;
    font-size: clamp(19px, 3vw, 29px);
    font-weight: 1000;
    margin: 4px 0;
}

.cinema-banner p {
    color: white;
    font-size: 14px;
    margin: 0;
}

/* SECTION TITLES */

.section-heading {
    color: #ffd34f;
    font-size: 25px;
    font-weight: 1000;
    margin: 15px 0 9px;
    text-shadow: 0 0 10px rgba(255, 194, 54, .25);
}

/* SELECTORS */

div[data-testid="stRadio"] label,
div[data-testid="stSelectbox"] label {
    color: #ffffff !important;
    font-weight: 800 !important;
}

div[data-testid="stSelectbox"] > div > div {
    background: #21113e;
    border: 1px solid #9e61e9;
    border-radius: 12px;
    color: #ffffff;
    min-height: 48px;
}

/* BUTTONS */

.stButton > button {
    background: linear-gradient(110deg, #32105f, #19133e);
    color: #ffffff;
    border: 1px solid #a34fff;
    border-radius: 11px;
    min-height: 43px;
    font-weight: 800;
    transition: .2s;
}

.stButton > button:hover {
    border: 2px solid #ffd34f;
    color: #ffd34f;
    box-shadow: 0 0 12px #a74cff;
}

/* PRIMARY SHOW MOVIES BUTTON */

div[data-testid="stButton"] button[kind="primary"] {
    background: linear-gradient(100deg, #ffb52e, #ffe477);
    color: #160c20;
    border: 2px solid #fff0a5;
    border-radius: 14px;
    font-size: 17px;
    font-weight: 1000;
    min-height: 53px;
    box-shadow: 0 0 15px #ffbd39;
}

/* MOVIE PANELS */

.movie-list-panel {
    background: linear-gradient(145deg, #190d37, #100d29);
    border: 2px solid #9c36ff;
    border-radius: 17px;
    padding: 14px;
    box-shadow: 0 0 13px rgba(153, 45, 255, .3);
}

.movie-detail-panel {
    background:
        radial-gradient(circle at 100% 100%, #201653, transparent 50%),
        linear-gradient(145deg, #170b32, #10152d);
    border: 2px solid #ffb72e;
    border-radius: 17px;
    padding: 15px;
    box-shadow:
        0 0 14px rgba(255, 175, 35, .35),
        inset 0 0 25px rgba(130, 70, 255, .1);
}

.movie-heading {
    color: #ffd34f;
    font-size: 25px;
    font-weight: 1000;
}

.movie-description {
    color: #eeeafa;
    font-size: 15px;
    line-height: 1.6;
}

.movie-info {
    background: linear-gradient(110deg, #32165c, #211b50);
    border: 1px solid #a44dff;
    border-radius: 12px;
    padding: 13px;
    line-height: 2;
    color: white;
    margin: 12px 0;
}

.selected-label {
    color: #ffd34f;
    font-size: 15px;
    font-weight: 900;
}

/* FOOTER */

.luxury-footer {
    text-align: center;
    margin-top: 30px;
    padding: 18px 5px;
    border-top: 2px solid #b45bff;
    border-bottom: 1px solid #a44dff;
    background: linear-gradient(90deg, transparent, #241044, transparent);
}

.luxury-footer h3 {
    color: #ffd34f;
    font-size: 22px;
    font-weight: 1000;
    margin: 4px;
}

.luxury-footer p {
    color: #ffffff;
    font-size: 13px;
    margin: 4px;
}

/* MOBILE DESIGN */

@media screen and (max-width: 700px) {

    .block-container {
        padding: 8px 10px 25px;
    }

    .luxury-header {
        padding: 23px 7px;
        border-radius: 15px;
    }

    .brand-title {
        font-size: clamp(25px, 7.5vw, 38px);
        letter-spacing: 0;
        overflow-wrap: anywhere;
    }

    .brand-subtitle {
        font-size: 10px;
        letter-spacing: 1px;
        line-height: 1.5;
    }

    .cinema-banner {
        min-height: 105px;
        padding: 15px 8px;
        margin-bottom: 12px;
    }

    .cinema-banner h2 {
        font-size: 21px;
    }

    .cinema-banner p {
        font-size: 12px;
    }

    .section-heading {
        font-size: 22px;
    }

    .movie-list-panel,
    .movie-detail-panel {
        padding: 11px;
    }

    .movie-heading {
        font-size: 22px;
    }

    /* Stack columns vertically on phone */
    div[data-testid="stHorizontalBlock"] {
        flex-wrap: wrap !important;
        gap: 10px !important;
    }

    div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] {
        flex: 1 1 100% !important;
        min-width: 100% !important;
        width: 100% !important;
    }
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# API FUNCTION
# ==========================================

def api_get(endpoint, params=None):

    request_params = dict(params or {})
    request_params["api_key"] = API_KEY

    try:
        response = requests.get(
            BASE_URL + endpoint,
            params=request_params,
            timeout=20
        )
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as error:
        st.error(f"TMDB connection error: {error}")
        return {}

# ==========================================
# SEARCH HERO
# ==========================================

@st.cache_data(ttl=86400)
def search_person(hero_name):

    data = api_get(
        "/search/person",
        {"query": hero_name, "language": "en-US"}
    )

    people = data.get("results", [])

    if not people:
        return None

    for person in people:
        if person.get("name", "").lower() == hero_name.lower():
            return person

    return people[0]

# ==========================================
# GET HERO MOVIES
# ==========================================

@st.cache_data(ttl=86400)
def get_hero_movies(hero_name, language):

    person = search_person(hero_name)

    if not person:
        return []

    data = api_get(
        f"/person/{person['id']}/movie_credits",
        {"language": "en-US"}
    )

    movies = data.get("cast", [])
    language_code = LANG_CODES[language]

    results = []
    seen = set()

    for movie in movies:

        movie_id = movie.get("id")

        if not movie_id or movie_id in seen:
            continue

        if movie.get("original_language") != language_code:
            continue

        if movie.get("order", 99) > 2:
            continue

        seen.add(movie_id)
        results.append(movie)

    results.sort(
        key=lambda m: m.get("release_date", ""),
        reverse=True
    )

    return results

# ==========================================
# GET MOVIE DETAILS
# ==========================================

@st.cache_data(ttl=86400)
def get_movie_details(movie_id):

    return api_get(
        f"/movie/{movie_id}",
        {"append_to_response": "credits"}
    )

# ==========================================
# DISPLAY SELECTED MOVIE
# ==========================================

def show_movie_details(movie, hero):

    details = get_movie_details(movie["id"])

    if not details:
        st.warning("Movie details are not available.")
        return

    poster = details.get("poster_path")

    if poster:
        st.image(
            IMAGE_URL + poster,
            use_container_width=True
        )
    else:
        st.info("Movie poster is not available.")

    st.markdown(
        f'<div class="movie-heading">{details.get("title", "Movie")}</div>',
        unsafe_allow_html=True
    )

    overview = details.get("overview")

    if overview:
        st.write(overview)
    else:
        st.info("Movie description is not available.")

    release = details.get("release_date") or "Not available"
    runtime = details.get("runtime") or "Not available"
    rating = details.get("vote_average", 0)

    st.markdown(
        f"""
        <div class="movie-info">
        📅 <b>Release Date:</b> {release}<br>
        ⏱️ <b>Runtime:</b> {runtime} minutes<br>
        ⭐ <b>TMDB Rating:</b> {rating}/10
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("### ⭐ Hero Details")

    st.write("**Hero:**", hero)
    st.write(
        "**Character:**",
        movie.get("character") or "Not available"
    )

    cast = details.get("credits", {}).get("cast", [])

    if cast:

        st.markdown("### 👥 Main Cast")

        for actor in cast[:8]:
            st.write(
                f"**{actor.get('name', 'Unknown')}** — "
                f"{actor.get('character') or 'Not available'}"
            )

    else:
        st.info("Cast details are not available.")

    st.caption(
        "Cast roles are shown as listed by TMDB; "
        "they may not identify heroine or villain roles."
    )

# ==========================================
# CINEMATIC HEADER
# ==========================================

st.markdown("""
<div class="luxury-header">
    <div class="header-decoration">👑 🎞️ 🎬 👑</div>
    <h1 class="brand-title">LANKE PRADEEP MOVIES</h1>
    <div class="brand-subtitle">
        ✦ YOUR CINEMA. YOUR STARS. YOUR ENTERTAINMENT. ✦
    </div>
</div>
""", unsafe_allow_html=True)

# ==========================================
# CINEMA BANNERS
# ==========================================

telugu_col, hindi_col = st.columns(2)

with telugu_col:
    st.markdown("""
    <div class="cinema-banner telugu-banner">
        <div class="banner-icon">🎞️</div>
        <h2>TELUGU CINEMA</h2>
        <p>Explore Telugu movie stars and their films.</p>
    </div>
    """, unsafe_allow_html=True)

with hindi_col:
    st.markdown("""
    <div class="cinema-banner hindi-banner">
        <div class="banner-icon">🎬</div>
        <h2>HINDI CINEMA</h2>
        <p>Explore Hindi movie stars and their films.</p>
    </div>
    """, unsafe_allow_html=True)

# ==========================================
# CHECK API KEY
# ==========================================

if not API_KEY:
    st.error("TMDB_API_KEY is missing from Streamlit Secrets.")
    st.stop()

# ==========================================
# LANGUAGE AND HERO SELECTION
# ==========================================

st.markdown(
    '<div class="section-heading">🌍 Choose Your Cinema</div>',
    unsafe_allow_html=True
)

language = st.radio(
    "Select Language",
    ["Telugu", "Hindi"],
    horizontal=True,
    key="cinema_language"
)

st.markdown(
    '<div class="section-heading">⭐ Choose Your Favourite Hero</div>',
    unsafe_allow_html=True
)

hero = st.selectbox(
    "Select Hero",
    HEROES[language],
    key="cinema_hero"
)

if st.button(
    "🔍 SHOW MOVIES",
    type="primary",
    use_container_width=True
):
    st.session_state["active_language"] = language
    st.session_state["active_hero"] = hero
    st.session_state["selected_movie_id"] = None

# ==========================================
# MOVIE RESULTS
# ==========================================

if "active_hero" in st.session_state:

    active_hero = st.session_state["active_hero"]
    active_language = st.session_state["active_language"]

    st.divider()

    with st.spinner(f"Loading movies of {active_hero}..."):
        movies = get_hero_movies(active_hero, active_language)

    if not movies:

        st.warning(
            "No matching movies found. TMDB may not have "
            "complete filmography information."
        )

    else:

        movie_ids = [m["id"] for m in movies]

        if st.session_state.get("selected_movie_id") not in movie_ids:
            st.session_state["selected_movie_id"] = movies[0]["id"]

        # ==================================
        # MOVIE LIST AND DETAILS
        # ==================================

        list_col, detail_col = st.columns([0.85, 1.5], gap="medium")

        # LEFT SIDE: MOVIE LIST

        with list_col:

            st.markdown('<div class="movie-list-panel">', unsafe_allow_html=True)

            st.markdown(
                f'<div class="movie-heading">🎬 {active_language} Movies</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                f'<div class="selected-label">⭐ Movies of {active_hero}</div>',
                unsafe_allow_html=True
            )

            st.caption("Select a movie to view its details.")

            for movie in movies:

                title = movie.get("title") or "Unknown Movie"
                release = movie.get("release_date") or ""
                year = release[:4] if release else "Year unknown"
                poster = movie.get("poster_path")

                image_col, button_col = st.columns([0.27, 0.73])

                with image_col:
                    if poster:
                        st.image(
                            IMAGE_URL + poster,
                            use_container_width=True
                        )
                    else:
                        st.write("🎬")

                with button_col:

                    selected = (
                        st.session_state["selected_movie_id"] == movie["id"]
                    )

                    label = (
                        f"⭐ {title} ({year})"
                        if selected
                        else f"› {title} ({year})"
                    )

                    if st.button(
                        label,
                        key=f"select_movie_{movie['id']}",
                        use_container_width=True
                    ):
                        st.session_state["selected_movie_id"] = movie["id"]
                        st.rerun()

            st.markdown("</div>", unsafe_allow_html=True)

        # RIGHT SIDE: MOVIE DETAILS

        with detail_col:

            st.markdown('<div class="movie-detail-panel">', unsafe_allow_html=True)

            st.markdown(
                '<div class="movie-heading">🎥 Movie Details</div>',
                unsafe_allow_html=True
            )

            selected_movie = next(
                (
                    m for m in movies
                    if m["id"] == st.session_state["selected_movie_id"]
                ),
                movies[0]
            )

            show_movie_details(selected_movie, active_hero)

            st.markdown("</div>", unsafe_allow_html=True)

# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="luxury-footer">
    <h3>👑 LANKE PRADEEP MOVIES 👑</h3>
    <p>Created by LANKE PRADEEP| AI & ML Project</p>
    <p>🎬 YOUR CINEMA. YOUR STARS. YOUR ENTERTAINMENT.</p>
</div>
""", unsafe_allow_html=True)
