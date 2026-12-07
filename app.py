
import streamlit as st
import requests
import os
import html

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="LANKE PRADEEP MOVIES",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==========================================
# TMDB CONFIGURATION
# ==========================================

BASE_URL = "https://api.themoviedb.org/3"
IMAGE_URL = "https://image.tmdb.org/t/p/w500"
BACKDROP_URL = "https://image.tmdb.org/t/p/w1280"

def get_api_key():
    try:
        return st.secrets["TMDB_API_KEY"]
    except Exception:
        return os.environ.get("TMDB_API_KEY", "")

API_KEY = get_api_key()

# ==========================================
# HERO LISTS
# ==========================================

TELUGU_HEROES = [
    "Prabhas", "Allu Arjun", "Jr NTR", "Ram Charan",
    "Mahesh Babu", "Pawan Kalyan", "Chiranjeevi",
    "Nani", "Vijay Deverakonda", "Ravi Teja",
    "Nagarjuna", "Venkatesh", "Ram Pothineni",
    "Naga Chaitanya", "Balakrishna", "Sumanth",
    "Tarun", "Manchu Manoj", "Manchu Vishnu",
    "Gopichand", "Nithiin", "Sharwanand",
    "Nikhil Siddhartha", "Adivi Sesh", "Varun Tej",
    "Sai Dharam Tej", "Vaisshnav Tej",
    "Bellamkonda Sreenivas", "Sudheer Babu",
    "Kalyan Ram"
]

HINDI_HEROES = [
    "Shah Rukh Khan", "Salman Khan", "Aamir Khan",
    "Hrithik Roshan", "Akshay Kumar", "Ranbir Kapoor",
    "Ranveer Singh", "Ajay Devgn", "Varun Dhawan",
    "Tiger Shroff", "Kartik Aaryan", "Shahid Kapoor",
    "Saif Ali Khan", "Sanjay Dutt"
]

HERO_ALIASES = {
    "Jr NTR": ["N. T. Rama Rao Jr.", "NTR", "Jr. NTR"],
    "Ram Pothineni": ["Ram Pothineni"],
    "Naga Chaitanya": ["Naga Chaitanya Akkineni"],
    "Nagarjuna": ["Akkineni Nagarjuna", "Nagarjuna Akkineni"],
    "Balakrishna": ["Nandamuri Balakrishna", "NBK"],
    "Allu Arjun": ["Allu Arjun"],
    "Ram Charan": ["Ram Charan"],
    "Pawan Kalyan": ["Pawan Kalyan"],
    "Chiranjeevi": ["Chiranjeevi"],
    "Mahesh Babu": ["Mahesh Babu"],
    "Venkatesh": ["Venkatesh Daggubati"],
    "Kalyan Ram": ["Nandamuri Kalyan Ram"],
    "Sai Dharam Tej": ["Sai Dharam Tej", "Sai Durgha Tej"],
    "Bellamkonda Sreenivas": ["Bellamkonda Sai Sreenivas"],
    "Vaisshnav Tej": ["Panja Vaisshnav Tej"],
    "Nikhil Siddhartha": ["Nikhil Siddhartha"],
    "Adivi Sesh": ["Adivi Sesh"]
}

KNOWN_PERSON_IDS = {
    "Naga Chaitanya": 237052,
    "Nagarjuna": 149958,
    "Balakrishna": 150529
}

# ==========================================
# LUXURY GOLD DESIGN
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600;700;800&family=Poppins:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
}

.stApp {
    background:
        radial-gradient(ellipse at top, #29200f 0%, #11100c 42%, #070707 100%);
    color: #f5ead0;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1100px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    font-family: 'Cinzel', serif !important;
    color: #e8c77b !important;
}

.luxury-header {
    text-align: center;
    padding: 35px 15px 28px;
    margin-bottom: 25px;
    border: 1px solid rgba(212,175,55,0.55);
    border-radius: 20px;
    background:
        linear-gradient(135deg, rgba(45,34,15,0.95),
        rgba(8,8,8,0.98));
    box-shadow: 0 0 28px rgba(212,175,55,0.12);
}

.luxury-header h1 {
    font-family: 'Cinzel', serif !important;
    font-size: clamp(27px, 6vw, 48px) !important;
    font-weight: 800 !important;
    letter-spacing: 3px;
    color: #f3d58a !important;
    text-shadow: 0 0 18px rgba(212,175,55,0.35);
    margin-bottom: 10px;
}

.luxury-header p {
    color: #d6c49b;
    font-size: 14px;
    letter-spacing: 2px;
}

.gold-line {
    width: 110px;
    height: 2px;
    background: linear-gradient(90deg, transparent, #d4af37, transparent);
    margin: 15px auto;
}

.section-title {
    font-family: 'Cinzel', serif;
    font-size: clamp(22px, 4vw, 30px);
    font-weight: 700;
    color: #edcf87;
    padding: 15px 0 12px;
    border-bottom: 1px solid rgba(212,175,55,0.4);
    margin-top: 25px;
    margin-bottom: 18px;
}

.gold-caption {
    color: #bca979;
    font-size: 12px;
    letter-spacing: 2px;
    text-align: center;
}

div[data-testid="stSelectbox"] label,
div[data-testid="stRadio"] label {
    color: #e7d5a8 !important;
    font-weight: 600;
}

div[data-testid="stSelectbox"] > div > div {
    background: #17140e !important;
    border: 1px solid #a8893e !important;
    border-radius: 10px !important;
    color: #f5e7c1 !important;
}

.stButton > button {
    width: 100%;
    min-height: 46px;
    background: linear-gradient(135deg, #d7b65c, #9c7626) !important;
    color: #100d07 !important;
    border: 1px solid #f0d58b !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    transition: 0.25s ease !important;
}

.stButton > button:hover {
    background: linear-gradient(135deg, #f4d98c, #c49a3d) !important;
    box-shadow: 0 0 18px rgba(212,175,55,0.35);
    transform: translateY(-2px);
}

.movie-card {
    background: linear-gradient(145deg, #211b10, #100e0a);
    border: 1px solid rgba(212,175,55,0.42);
    border-radius: 12px;
    padding: 12px 15px;
    margin: 7px 0 3px;
    color: #f4e4bd;
    font-weight: 500;
}

.movie-detail-panel {
    background: linear-gradient(145deg, #211b10, #0c0b08);
    border: 1px solid #c6a34a;
    border-radius: 15px;
    padding: 18px;
    margin: 8px 0 20px;
    box-shadow: 0 0 22px rgba(212,175,55,0.12);
}

.detail-label {
    color: #d9b95f;
    font-weight: 700;
}

.detail-value {
    color: #eee3c9;
}

div[data-testid="stMetric"] {
    background: #17130b;
    border: 1px solid rgba(212,175,55,0.4);
    border-radius: 10px;
    padding: 10px;
}

div[data-testid="stMetricLabel"] {
    color: #c9b477 !important;
}

div[data-testid="stMetricValue"] {
    color: #f0d58b !important;
}

hr {
    border-color: rgba(212,175,55,0.25);
}

footer {
    visibility: hidden;
}

#MainMenu {
    visibility: hidden;
}

.luxury-footer {
    text-align: center;
    padding: 25px 10px;
    margin-top: 40px;
    border-top: 1px solid rgba(212,175,55,0.4);
    color: #bca979;
    font-size: 12px;
    letter-spacing: 1px;
}

@media(max-width: 600px) {
    .block-container {
        padding-left: 12px;
        padding-right: 12px;
    }

    .luxury-header {
        padding: 25px 10px;
    }

    .luxury-header h1 {
        letter-spacing: 1.5px;
    }

    .movie-detail-panel {
        padding: 12px;
    }
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# API FUNCTION
# ==========================================

@st.cache_data(ttl=86400, show_spinner=False)
def api_get(endpoint, params=None):
    if not API_KEY:
        return {}

    if params is None:
        params = {}

    params = dict(params)
    params["api_key"] = API_KEY

    try:
        response = requests.get(
            BASE_URL + endpoint,
            params=params,
            timeout=25
        )
        response.raise_for_status()
        return response.json()
    except requests.RequestException:
        return {}

# ==========================================
# SEARCH HERO
# ==========================================

@st.cache_data(ttl=86400, show_spinner=False)
def search_person(hero_name):
    if hero_name in KNOWN_PERSON_IDS:
        return KNOWN_PERSON_IDS[hero_name]

    search_names = [hero_name]
    search_names.extend(HERO_ALIASES.get(hero_name, []))

    for name in search_names:
        data = api_get("/search/person", {"query": name})

        results = data.get("results", [])

        if results:
            exact = [
                p for p in results
                if p.get("name", "").lower() == name.lower()
            ]

            person = exact[0] if exact else results[0]
            return person.get("id")

    return None

# ==========================================
# GET HERO MOVIES
# ==========================================

@st.cache_data(ttl=86400, show_spinner=False)
def get_hero_movies(hero_name, language):
    person_id = search_person(hero_name)

    if not person_id:
        return [], None

    data = api_get(
        f"/person/{person_id}/movie_credits",
        {"language": "en-US"}
    )

    credits = data.get("cast", [])

    credits = [
        movie for movie in credits
        if not movie.get("video", False)
        and movie.get("title")
        and not movie.get("character", "").lower().startswith("voice")
    ]

    # Prefer films in the selected original language.
    filtered = [
        movie for movie in credits
        if movie.get("original_language") == language
    ]

    if filtered:
        credits = filtered
    else:
        credits = []

    # Remove duplicate movie IDs.
    unique = {}
    for movie in credits:
        unique[movie["id"]] = movie

    movies = list(unique.values())

    movies.sort(
        key=lambda x: x.get("release_date") or "0000-00-00",
        reverse=True
    )

    return movies, person_id

# ==========================================
# MOVIE DETAILS
# ==========================================

@st.cache_data(ttl=86400, show_spinner=False)
def get_movie_details(movie_id):
    return api_get(
        f"/movie/{movie_id}",
        {"append_to_response": "credits"}
    )

def get_year(movie):
    date = movie.get("release_date", "")
    if date and len(date) >= 4:
        return date[:4]
    return "Year not listed"

def money(value):
    if not value:
        return "Not listed in TMDB"
    return "$" + format(value, ",")

# ==========================================
# DISPLAY MOVIE DETAILS
# ==========================================

def show_movie_details(movie, hero_name, person_id):
    movie_id = movie.get("id")
    details = get_movie_details(movie_id)

    if not details or not details.get("id"):
        st.warning("Movie details are currently unavailable. Please try again.")
        return

    credits = details.get("credits", {})
    cast = credits.get("cast", [])
    crew = credits.get("crew", [])

    poster = details.get("poster_path")
    backdrop = details.get("backdrop_path")

    st.markdown('<div class="gold-line"></div>', unsafe_allow_html=True)

    # Backdrop
    if backdrop:
        st.image(BACKDROP_URL + backdrop, use_container_width=True)

    st.markdown(
        f'<div class="movie-detail-panel"><h2>{html.escape(details.get("title") or "Movie Details")}</h2></div>',
        unsafe_allow_html=True
    )

    poster_col, info_col = st.columns([1, 1.6])

    with poster_col:
        if poster:
            st.image(IMAGE_URL + poster, use_container_width=True)
        else:
            st.info("Poster not available in TMDB.")

    with info_col:
        release_date = details.get("release_date") or "Not listed in TMDB"
        runtime = details.get("runtime")
        runtime_text = f"{runtime} minutes" if runtime else "Not listed in TMDB"

        rating = details.get("vote_average")
        rating_text = f"{rating:.1f}/10" if rating else "Not rated"

        st.markdown(f"**Release date:** {release_date}")
        st.markdown(f"**Year:** {get_year(details)}")
        st.markdown(f"**Runtime:** {runtime_text}")
        st.markdown(f"**Rating:** ⭐ {rating_text}")
        st.markdown(f"**Status:** {details.get('status') or 'Not listed in TMDB'}")

        genres = details.get("genres", [])
        genre_text = ", ".join(g["name"] for g in genres)
        st.markdown(f"**Genres:** {genre_text or 'Not listed in TMDB'}")

        st.markdown(f"**Original language:** {details.get('original_language', 'Unknown').upper()}")

        countries = details.get("production_countries", [])
        country_text = ", ".join(c["name"] for c in countries)
        st.markdown(f"**Countries:** {country_text or 'Not listed in TMDB'}")

    st.markdown("### ✨ Movie Story")

    overview = details.get("overview")
    st.write(overview if overview else "Story description not listed in TMDB.")

    st.markdown("### 🎬 Movie Information")

    col1, col2 = st.columns(2)

    directors = [
        p["name"] for p in crew
        if p.get("job") == "Director"
    ]

    writers = [
        p["name"] for p in crew
        if p.get("job") in ["Writer", "Screenplay", "Story"]
    ]

    producers = [
        p["name"] for p in crew
        if p.get("job") == "Producer"
    ]

    with col1:
        st.markdown("**Director**")
        st.write(", ".join(dict.fromkeys(directors)) or "Not listed in TMDB")

        st.markdown("**Writers**")
        st.write(", ".join(dict.fromkeys(writers)) or "Not listed in TMDB")

    with col2:
        st.markdown("**Producers**")
        st.write(", ".join(dict.fromkeys(producers)) or "Not listed in TMDB")

        st.markdown("**Music / Composer**")
        music = [
            p["name"] for p in crew
            if p.get("job") in ["Original Music Composer", "Music"]
        ]
        st.write(", ".join(dict.fromkeys(music)) or "Not listed in TMDB")

    st.markdown("### 🌟 Hero Information")

    hero_credit = next(
        (
            person for person in cast
            if person.get("id") == person_id
        ),
        None
    )

    if hero_credit:
        st.write(f"**Hero:** {hero_name}")
        st.write(f"**Character:** {hero_credit.get('character') or 'Not listed in TMDB'}")
    else:
        st.write(f"**Hero:** {hero_name}")
        st.write("Character information not listed in TMDB.")

    st.markdown("### 🎭 Main Cast")

    if cast:
        for person in cast[:20]:
            character = person.get("character") or "Role not listed"
            st.write(f"• **{person.get('name', 'Unknown')}** — {character}")
    else:
        st.write("Cast information not listed in TMDB.")

    st.markdown("### 💰 Box Office")

    money_col1, money_col2 = st.columns(2)

    with money_col1:
        st.metric("Budget", money(details.get("budget")))

    with money_col2:
        st.metric("Box Office", money(details.get("revenue")))

    languages = details.get("spoken_languages", [])
    language_text = ", ".join(
        language.get("english_name", "")
        for language in languages
        if language.get("english_name")
    )

    st.markdown(f"**Spoken languages:** {language_text or 'Not listed in TMDB'}")

    st.markdown('<div class="gold-line"></div>', unsafe_allow_html=True)

# ==========================================
# MAIN HEADER
# ==========================================

st.markdown("""
<div class="luxury-header">
    <div class="gold-caption">THE ULTIMATE CINEMA EXPERIENCE</div>
    <h1>LANKE PRADEEP MOVIES</h1>
    <div class="gold-line"></div>
    <p>DISCOVER • EXPLORE • ENJOY</p>
    <div class="gold-caption">TELUGU CINEMA &nbsp; | &nbsp; HINDI CINEMA</div>
</div>
""", unsafe_allow_html=True)

if not API_KEY:
    st.error(
        "TMDB API key not found. Please check your Streamlit Secrets "
        "and make sure the key name is TMDB_API_KEY."
    )
    st.stop()

# ==========================================
# LANGUAGE SELECTION
# ==========================================

st.markdown(
    '<div class="section-title">✦ SELECT YOUR CINEMA ✦</div>',
    unsafe_allow_html=True
)

language_choice = st.radio(
    "Choose Language",
    ["Telugu Cinema", "Hindi Cinema"],
    horizontal=True,
    key="language_choice"
)

if language_choice == "Telugu Cinema":
    selected_language = "te"
    heroes = TELUGU_HEROES
    section_name = "TELUGU CINEMA"
else:
    selected_language = "hi"
    heroes = HINDI_HEROES
    section_name = "HINDI CINEMA"

st.markdown(
    f'<div class="section-title">✦ {section_name} ✦</div>',
    unsafe_allow_html=True
)

# ==========================================
# HERO SELECTION
# ==========================================

selected_hero = st.selectbox(
    "Choose Your Favourite Hero",
    heroes,
    key="selected_hero"
)

if st.button("✦ EXPLORE MOVIES ✦", use_container_width=True):
    st.session_state["loaded_hero"] = selected_hero
    st.session_state["loaded_language"] = selected_language
    st.session_state["selected_movie_id"] = None

# ==========================================
# MOVIE LIST
# ==========================================

if (
    st.session_state.get("loaded_hero")
    and st.session_state.get("loaded_language") == selected_language
):
    hero_name = st.session_state["loaded_hero"]

    st.markdown('<div class="gold-line"></div>', unsafe_allow_html=True)

    st.markdown(
        f'<div class="section-title">🎬 {html.escape(hero_name.upper())} MOVIES</div>',
        unsafe_allow_html=True
    )

    with st.spinner(f"Finding movies of {hero_name}..."):
        movies, person_id = get_hero_movies(
            hero_name,
            selected_language
        )

    if not person_id:
        st.error(
            "Hero not found in TMDB. Please try another hero."
        )

    elif not movies:
        st.warning(
            "No matching Telugu/Hindi movies found in TMDB for this hero. "
            "Older or less-known films may not be listed."
        )

    else:
        st.success(f"Found {len(movies)} movies in TMDB.")

        for index, movie in enumerate(movies):
            movie_id = movie.get("id")
            title = movie.get("title") or "Untitled Movie"
            year = get_year(movie)

            label = f"🎬  {title}  |  {year}"

            with st.container():
                st.markdown(
                    f'<div class="movie-card">{html.escape(label)}</div>',
                    unsafe_allow_html=True
                )

                if st.button(
                    "VIEW MOVIE DETAILS  ✦",
                    key=f"movie_{movie_id}_{index}",
                    use_container_width=True
                ):
                    if st.session_state.get("selected_movie_id") == movie_id:
                        st.session_state["selected_movie_id"] = None
                    else:
                        st.session_state["selected_movie_id"] = movie_id

                # Only the selected movie displays its details.
                if st.session_state.get("selected_movie_id") == movie_id:
                    show_movie_details(
                        movie,
                        hero_name,
                        person_id
                    )

# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="luxury-footer">
    <div class="gold-line"></div>
    <div style="font-family:Cinzel,serif; color:#e8c77b; font-size:18px;">
        LANKE PRADEEP MOVIES
    </div>
    <p>YOUR CINEMA • YOUR EXPERIENCE</p>
    <p>Created by Pradeep | AI & ML Project</p>
    <div class="gold-caption">POWERED BY TMDB</div>
</div>
""", unsafe_allow_html=True)
