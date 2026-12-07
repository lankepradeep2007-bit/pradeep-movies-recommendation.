
import streamlit as st
import requests
import os

# ==========================================
# PAGE SETTINGS
# ==========================================

st.set_page_config(
    page_title="LANKE PRADEEP MOVIES",
    page_icon="🎬",
    layout="wide"
)

BASE_URL = "https://api.themoviedb.org/3"
IMAGE_URL = "https://image.tmdb.org/t/p/w500"

# ==========================================
# API KEY
# ==========================================

try:
    API_KEY = st.secrets["TMDB_API_KEY"]
except Exception:
    API_KEY = os.environ.get("TMDB_API_KEY", "")

# ==========================================
# HEROES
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
# DESIGN
# ==========================================

st.markdown("""
<style>

.stApp {
    background:
    radial-gradient(ellipse at top, #24104c 0%, #090b20 55%, #050817 100%);
    color: white;
}

.block-container {
    max-width: 1450px;
    padding-top: 1rem;
    padding-bottom: 2rem;
}

.welcome-title {
    text-align: center;
    color: #ffd34f;
    font-size: clamp(27px, 5vw, 62px);
    font-weight: 1000;
    letter-spacing: 2px;
    text-shadow: 0 0 20px #a66bff;
    margin: 15px 0 0 0;
    white-space: nowrap;
}

.tagline {
    text-align: center;
    color: #ffffff;
    font-size: 16px;
    letter-spacing: 3px;
    font-weight: bold;
    margin-bottom: 25px;
}

.cinema-card {
    border: 2px solid #7852dc;
    border-radius: 18px;
    padding: 22px 15px;
    min-height: 105px;
    background: linear-gradient(110deg, #201044, #182c65);
    text-align: center;
    margin-bottom: 20px;
}

.cinema-card h2 {
    color: #ffd34f;
    font-size: 27px;
    font-weight: 900;
    margin: 0;
}

.cinema-card p {
    color: white;
    font-size: 14px;
    margin-bottom: 0;
}

.section-heading {
    color: #ffd34f;
    font-size: 27px;
    font-weight: 900;
}

.movie-panel {
    background: linear-gradient(140deg, #180d34, #10142e);
    border: 2px solid #7041a9;
    border-radius: 17px;
    padding: 15px;
    min-height: 350px;
}

.movie-name {
    color: #ffd34f;
    font-size: 27px;
    font-weight: 900;
}

.movie-description {
    color: #eeeeff;
    font-size: 16px;
    line-height: 1.6;
}

.detail-card {
    background: #242044;
    border: 1px solid #594b88;
    border-radius: 13px;
    padding: 14px;
    margin-top: 12px;
}

.stButton > button {
    width: 100%;
    border-radius: 12px;
    border: 1px solid #6e5a9e;
    background: linear-gradient(100deg, #30204f, #191d3e);
    color: white;
    font-weight: bold;
    text-align: left;
    min-height: 43px;
}

.stButton > button:hover {
    border: 2px solid #ffd34f;
    color: #ffd34f;
    background: #33205b;
}

div[data-testid="stSelectbox"] label,
div[data-testid="stRadio"] label {
    color: white !important;
    font-weight: bold;
}

div[data-testid="stSelectbox"] > div > div {
    background: #211b3c;
    color: white;
    border-radius: 12px;
}

.footer {
    text-align: center;
    color: #ffe17a;
    border-top: 2px solid #7751be;
    padding-top: 18px;
    margin-top: 30px;
    font-weight: bold;
}

@media (max-width: 700px) {
    .welcome-title {
        font-size: 25px;
        letter-spacing: 0;
    }
    .tagline {
        font-size: 11px;
        letter-spacing: 1px;
    }
    .cinema-card h2 {
        font-size: 19px;
    }
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# API FUNCTION
# ==========================================

def api_get(endpoint, params=None):

    params = dict(params or {})
    params["api_key"] = API_KEY

    try:
        response = requests.get(
            BASE_URL + endpoint,
            params=params,
            timeout=20
        )
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as e:
        st.error(f"TMDB connection problem: {e}")
        return {}

# ==========================================
# SEARCH HERO
# ==========================================

@st.cache_data(ttl=86400)
def search_person(name):

    data = api_get(
        "/search/person",
        {"query": name, "language": "en-US"}
    )

    people = data.get("results", [])

    if not people:
        return None

    for person in people:
        if person.get("name", "").lower() == name.lower():
            return person

    return people[0]

# ==========================================
# GET MOVIES
# ==========================================

@st.cache_data(ttl=86400)
def get_hero_movies(hero, language):

    person = search_person(hero)

    if not person:
        return []

    data = api_get(
        f"/person/{person['id']}/movie_credits",
        {"language": "en-US"}
    )

    movies = data.get("cast", [])
    code = LANG_CODES[language]

    results = []
    seen = set()

    for movie in movies:

        movie_id = movie.get("id")

        if not movie_id or movie_id in seen:
            continue

        if movie.get("original_language") != code:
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
# MOVIE DETAILS
# ==========================================

@st.cache_data(ttl=86400)
def get_movie_details(movie_id):

    return api_get(
        f"/movie/{movie_id}",
        {"append_to_response": "credits"}
    )

# ==========================================
# SHOW SELECTED MOVIE
# ==========================================

def show_details(movie, hero):

    details = get_movie_details(movie["id"])

    if not details:
        st.warning("Movie details are unavailable.")
        return

    poster = details.get("poster_path")

    if poster:
        st.image(
            IMAGE_URL + poster,
            use_container_width=True
        )
    else:
        st.info("Poster not available.")

    st.markdown(
        f'<div class="movie-name">{details.get("title", "Movie")}</div>',
        unsafe_allow_html=True
    )

    overview = details.get("overview")

    if overview:
        st.write(overview)
    else:
        st.info("Description not available.")

    release = details.get("release_date") or "Not available"
    runtime = details.get("runtime") or "Not available"
    rating = details.get("vote_average", 0)

    st.markdown(
        f"""
        <div class="detail-card">
        📅 <b>Release Date:</b> {release}<br><br>
        ⏱️ <b>Runtime:</b> {runtime} minutes<br><br>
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
        st.markdown("### 🎭 Main Cast")

        for actor in cast[:10]:
            st.write(
                f"**{actor.get('name', 'Unknown')}** — "
                f"{actor.get('character') or 'Not available'}"
            )

        st.caption(
            "TMDB cast listings may not identify heroine or villain roles."
        )
    else:
        st.info("Cast information not available.")

# ==========================================
# HEADER
# ==========================================

st.markdown("""
<h1 class="welcome-title">LANKE PRADEEP MOVIES</h1>
<p class="tagline">
YOUR CINEMA. YOUR STARS. YOUR ENTERTAINMENT.
</p>
""", unsafe_allow_html=True)

# ==========================================
# CINEMA CARDS
# ==========================================

left_card, right_card = st.columns(2)

with left_card:
    st.markdown("""
    <div class="cinema-card">
        <h2>🎞️ TELUGU CINEMA</h2>
        <p>Explore Telugu movie stars and their films.</p>
    </div>
    """, unsafe_allow_html=True)

with right_card:
    st.markdown("""
    <div class="cinema-card">
        <h2>🎬 HINDI CINEMA</h2>
        <p>Explore Hindi movie stars and their films.</p>
    </div>
    """, unsafe_allow_html=True)

# ==========================================
# API KEY CHECK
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

language_col, hero_col, search_col = st.columns([1, 2, 1])

with language_col:
    language = st.radio(
        "Select Language",
        ["Telugu", "Hindi"],
        horizontal=True,
        key="language_choice"
    )

with hero_col:
    hero = st.selectbox(
        "⭐ Choose Your Favourite Hero",
        HEROES[language],
        key="hero_choice"
    )

with search_col:
    st.write("")
    st.write("")
    search_clicked = st.button(
        "🔍 SHOW MOVIES",
        use_container_width=True
    )

if search_clicked:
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

    with st.spinner(f"Finding movies of {active_hero}..."):
        movies = get_hero_movies(active_hero, active_language)

    if not movies:
        st.warning(
            "No matching movies found. TMDB may not contain "
            "all films for this actor."
        )

    else:

        movie_ids = [m["id"] for m in movies]

        if st.session_state.get("selected_movie_id") not in movie_ids:
            st.session_state["selected_movie_id"] = movie_ids[0]

        list_col, detail_col = st.columns([0.95, 1.45], gap="medium")

        # LEFT: MOVIE LIST
        with list_col:

            st.markdown(
                f'<div class="section-heading">🎬 {active_language} Movies</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                f"### ⭐ Movies of {active_hero}"
            )

            st.caption("Select a movie to view its poster and details.")

            for movie in movies:

                title = movie.get("title") or "Unknown Movie"
                date = movie.get("release_date") or ""
                year = date[:4] if date else "Year unknown"

                selected = (
                    movie["id"] ==
                    st.session_state["selected_movie_id"]
                )

                label = f"▶ {title} ({year})"

                if selected:
                    label = f"⭐ {title} ({year})"

                if st.button(
                    label,
                    key=f"movie_{movie['id']}",
                    use_container_width=True
                ):
                    st.session_state["selected_movie_id"] = movie["id"]
                    st.rerun()

        # RIGHT: SELECTED MOVIE DETAILS
        with detail_col:

            st.markdown(
                '<div class="movie-panel">',
                unsafe_allow_html=True
            )

            selected_movie = next(
                (
                    m for m in movies
                    if m["id"] == st.session_state["selected_movie_id"]
                ),
                movies[0]
            )

            show_details(selected_movie, active_hero)

            st.markdown("</div>", unsafe_allow_html=True)

# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="footer">
    👑 LANKE PRADEEP MOVIES<br>
    Created by Pradeep | AI & ML Project
</div>
""", unsafe_allow_html=True)
