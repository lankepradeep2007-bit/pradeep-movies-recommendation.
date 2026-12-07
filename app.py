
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
    layout="wide"
)

BASE_URL = "https://api.themoviedb.org/3"
IMAGE_URL = "https://image.tmdb.org/t/p/w500"
BACKDROP_URL = "https://image.tmdb.org/t/p/w1280"

try:
    API_KEY = st.secrets["TMDB_API_KEY"]
except Exception:
    API_KEY = os.environ.get("TMDB_API_KEY", "")

# ==========================================
# ALL 29 HEROES
# ==========================================

HEROES = {
    "Telugu": [
        "Prabhas", "Allu Arjun", "Jr NTR", "Ram Charan",
        "Mahesh Babu", "Pawan Kalyan", "Chiranjeevi",
        "Nani", "Vijay Deverakonda", "Ravi Teja",
        "Nagarjuna", "Venkatesh", "Ram Pothineni",
        "Naga Chaitanya", "Balakrishna"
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
# CINEMATIC LUXURY DESIGN
# ==========================================

st.markdown("""
<style>
.stApp {
    background:
        radial-gradient(ellipse at 50% 0%, #49106f 0%, transparent 38%),
        radial-gradient(ellipse at 100% 55%, #21104c 0%, transparent 40%),
        linear-gradient(145deg, #080516, #100923 55%, #050817);
    color: white;
}

.block-container {
    max-width: 1200px;
    padding: 12px 18px 30px;
}

.luxury-header {
    text-align: center;
    padding: 27px 12px 23px;
    border: 2px solid #e6a72d;
    border-radius: 19px;
    background:
        radial-gradient(ellipse at 50% 100%, #6922a1 0%, transparent 55%),
        linear-gradient(100deg, #100624, #31105c, #100624);
    box-shadow: 0 0 16px #8c39ff,
        inset 0 0 30px rgba(255,183,54,.12);
    margin-bottom: 22px;
}

.header-decoration {
    font-size: 29px;
}

.brand-title {
    color: #ffd15b;
    font-size: clamp(27px, 5vw, 58px);
    line-height: 1.2;
    font-weight: 1000;
    letter-spacing: 1px;
    text-shadow: 0 0 16px #ffb52e;
    margin: 0;
}

.brand-subtitle {
    color: white;
    font-size: clamp(10px, 2vw, 16px);
    font-weight: 800;
    letter-spacing: 2px;
    margin-top: 9px;
}

.cinema-banner {
    min-height: 125px;
    padding: 20px 12px;
    border-radius: 18px;
    text-align: center;
    border: 2px solid #b75cff;
    box-shadow: 0 0 12px rgba(175,65,255,.55);
    margin: 5px 0 18px;
}

.telugu-banner {
    background: linear-gradient(110deg,#37104f,#190b38,#7a2c16);
}

.hindi-banner {
    background: linear-gradient(110deg,#10264c,#101038,#174c82);
}

.banner-icon {
    font-size: 30px;
}

.cinema-banner h2 {
    color: #ffd34f;
    font-size: clamp(19px,3vw,27px);
    font-weight: 1000;
    margin: 4px 0;
}

.cinema-banner p {
    color: white;
    font-size: 14px;
}

.section-heading {
    color: #ffd34f;
    font-size: 25px;
    font-weight: 1000;
    margin: 20px 0 10px;
    text-shadow: 0 0 10px rgba(255,194,54,.25);
}

div[data-testid="stRadio"] label,
div[data-testid="stSelectbox"] label {
    color: white !important;
    font-weight: 800 !important;
}

div[data-testid="stSelectbox"] > div > div {
    background: #21113e;
    border: 1px solid #9e61e9;
    border-radius: 12px;
    color: white;
    min-height: 48px;
}

.stButton > button {
    background: linear-gradient(110deg,#32105f,#19133e);
    color: white;
    border: 1px solid #a34fff;
    border-radius: 11px;
    min-height: 45px;
    font-weight: 800;
}

.stButton > button:hover {
    border: 2px solid #ffd34f;
    color: #ffd34f;
    box-shadow: 0 0 12px #a74cff;
}

div[data-testid="stButton"] button[kind="primary"] {
    background: linear-gradient(100deg,#ffb52e,#ffe477);
    color: #160c20;
    border: 2px solid #fff0a5;
    border-radius: 14px;
    font-size: 17px;
    font-weight: 1000;
    min-height: 53px;
    box-shadow: 0 0 15px #ffbd39;
}

.movie-detail-panel {
    background:
        radial-gradient(circle at 100% 100%,#201653,transparent 50%),
        linear-gradient(145deg,#170b32,#10152d);
    border: 2px solid #ffb72e;
    border-radius: 17px;
    padding: 15px;
    box-shadow: 0 0 14px rgba(255,175,35,.35);
    margin: 8px 0 20px;
}

.movie-heading {
    color: #ffd34f;
    font-size: 25px;
    font-weight: 1000;
}

.movie-info {
    background: linear-gradient(110deg,#32165c,#211b50);
    border: 1px solid #a44dff;
    border-radius: 12px;
    padding: 13px;
    color: white;
    margin: 12px 0;
}

.movie-info p {
    margin: 7px 0;
}

.luxury-footer {
    text-align: center;
    margin-top: 30px;
    padding: 18px 5px;
    border-top: 2px solid #b45bff;
    border-bottom: 1px solid #a44dff;
    background: linear-gradient(90deg,transparent,#241044,transparent);
}

.luxury-footer h3 {
    color: #ffd34f;
    font-size: 22px;
    font-weight: 1000;
}

.luxury-footer p {
    color: white;
    font-size: 13px;
}

@media screen and (max-width:700px) {
    .block-container {
        padding: 8px 10px 25px;
    }
    .luxury-header {
        padding: 23px 7px;
    }
    .brand-title {
        font-size: clamp(25px,7.5vw,38px);
        letter-spacing: 0;
        overflow-wrap: anywhere;
    }
    .brand-subtitle {
        font-size: 10px;
        letter-spacing: 1px;
    }
    .cinema-banner {
        min-height: 105px;
        padding: 15px 8px;
    }
    .cinema-banner h2 {
        font-size: 21px;
    }
    .section-heading {
        font-size: 22px;
    }
    .movie-heading {
        font-size: 22px;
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
            timeout=25
        )
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException:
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
# FULL MOVIE DETAILS
# ==========================================

@st.cache_data(ttl=86400)
def get_movie_details(movie_id):
    return api_get(
        f"/movie/{movie_id}",
        {
            "language": "en-US",
            "append_to_response": "credits"
        }
    )


# ==========================================
# ALTERNATIVE RELEASE DATE SEARCH
# ==========================================

@st.cache_data(ttl=86400)
def get_release_dates(movie_id):
    return api_get(f"/movie/{movie_id}/release_dates")


def get_best_release_date(movie, details):
    # First try the hero movie-credit record.
    date = movie.get("release_date")

    if date:
        return date

    # Next try the full movie record.
    date = details.get("release_date")

    if date:
        return date

    # Finally check regional release dates.
    data = get_release_dates(movie["id"])
    countries = data.get("results", [])

    # Prefer India, then original available release records.
    countries.sort(
        key=lambda item: 0 if item.get("iso_3166_1") == "IN" else 1
    )

    for country in countries:
        for release in country.get("release_dates", []):
            date = release.get("release_date", "")
            if date:
                return date[:10]

    return ""


def get_movie_year(movie):
    details = get_movie_details(movie["id"])
    date = get_best_release_date(movie, details)

    if date and len(date) >= 4:
        return date[:4]

    return "Year not listed"


# ==========================================
# DISPLAY MOVIE DETAILS
# ==========================================

def show_movie_details(movie, hero):
    details = get_movie_details(movie["id"])

    if not details or not details.get("id"):
        st.warning("TMDB could not provide this movie's full record.")
        return

    credits = details.get("credits", {})
    cast = credits.get("cast", [])
    crew = credits.get("crew", [])

    title = details.get("title") or details.get("original_title") or "Title not listed"
    original_title = details.get("original_title")
    tagline = details.get("tagline")
    overview = details.get("overview")

    release_date = get_best_release_date(movie, details)
    year = release_date[:4] if release_date else "Not listed in TMDB"

    poster = details.get("poster_path")
    backdrop = details.get("backdrop_path")

    # Movie backdrop
    if backdrop:
        st.image(BACKDROP_URL + backdrop, use_container_width=True)

    st.markdown(
        f'<div class="movie-heading">🎥 {html.escape(title)}</div>',
        unsafe_allow_html=True
    )

    if tagline:
        st.markdown(f"*{tagline}*")

    # Poster
    if poster:
        st.image(IMAGE_URL + poster, width=280)
    else:
        st.info("Poster not listed in TMDB.")

    # Story
    st.markdown("### 📖 Movie Story")

    if overview:
        st.write(overview)
    else:
        st.info("Story description not listed in TMDB.")

    # Main information
    runtime = details.get("runtime")
    rating = details.get("vote_average")
    votes = details.get("vote_count")
    status = details.get("status")
    budget = details.get("budget")
    revenue = details.get("revenue")

    genres = [
        item.get("name")
        for item in details.get("genres", [])
        if item.get("name")
    ]

    countries = [
        item.get("name")
        for item in details.get("production_countries", [])
        if item.get("name")
    ]

    languages = [
        item.get("english_name")
        for item in details.get("spoken_languages", [])
        if item.get("english_name")
    ]

    st.markdown("### 📋 Movie Information")

    info_col1, info_col2 = st.columns(2)

    with info_col1:
        st.write("📅 **Release date:**", release_date or "Not listed in TMDB")
        st.write("🗓️ **Release year:**", year)
        st.write("⏱️ **Runtime:**", f"{runtime} minutes" if runtime else "Not listed in TMDB")
        st.write("⭐ **TMDB rating:**", f"{rating}/10" if rating is not None else "Not listed in TMDB")
        st.write("🗳️ **Rating votes:**", votes if votes is not None else "Not listed in TMDB")

    with info_col2:
        st.write("🎞️ **Status:**", status or "Not listed in TMDB")
        st.write("🎭 **Genres:**", ", ".join(genres) if genres else "Not listed in TMDB")
        st.write("🌍 **Countries:**", ", ".join(countries) if countries else "Not listed in TMDB")
        st.write("🗣️ **Languages:**", ", ".join(languages) if languages else "Not listed in TMDB")
        st.write("🎬 **Original title:**", original_title or "Not listed in TMDB")

    # Budget and revenue
    st.markdown("### 💰 Production Information")

    money_col1, money_col2 = st.columns(2)

    with money_col1:
        st.write(
            "💵 **Budget:**",
            f"${budget:,}" if budget else "Not listed in TMDB"
        )

    with money_col2:
        st.write(
            "💰 **Box office revenue:**",
            f"${revenue:,}" if revenue else "Not listed in TMDB"
        )

    # Director
    st.markdown("### 🎬 Director")

    directors = [
        person.get("name")
        for person in crew
        if person.get("job") == "Director"
    ]

    if directors:
        st.write(", ".join(dict.fromkeys(directors)))
    else:
        st.info("Director information not listed in TMDB.")

    # Writers
    st.markdown("### ✍️ Writers")

    writers = [
        person.get("name")
        for person in crew
        if person.get("job") in ["Writer", "Screenplay", "Story"]
    ]

    if writers:
        st.write(", ".join(dict.fromkeys(writers)))
    else:
        st.info("Writer information not listed in TMDB.")

    # Producers
    st.markdown("### 🎥 Producers")

    producers = [
        person.get("name")
        for person in crew
        if person.get("job") == "Producer"
    ]

    if producers:
        st.write(", ".join(dict.fromkeys(producers)))
    else:
        st.info("Producer information not listed in TMDB.")

    # Music
    st.markdown("### 🎵 Music Department")

    music_people = [
        person.get("name")
        for person in crew
        if person.get("job") in [
            "Original Music Composer",
            "Music",
            "Music Director"
        ]
    ]

    if music_people:
        st.write(", ".join(dict.fromkeys(music_people)))
    else:
        st.info("Music information not listed in TMDB.")

    # Hero information
    st.markdown("### ⭐ Hero Details")
    st.write("**Hero:**", hero)

    character = movie.get("character")

    if not character:
        person = search_person(hero)
        person_id = person.get("id") if person else None

        if person_id:
            for actor in cast:
                if actor.get("id") == person_id:
                    character = actor.get("character")
                    break

    st.write(
        "**Character:**",
        character or "Not listed in TMDB"
    )

    # Main cast
    st.markdown("### 👥 Main Cast")

    if cast:
        for actor in cast[:20]:
            actor_name = actor.get("name") or "Name not listed"
            actor_character = actor.get("character") or "Character not listed"

            st.write(f"**{actor_name}** — {actor_character}")
    else:
        st.info("Cast information not listed in TMDB.")

    st.caption(
        "Cast and crew information is based on TMDB records. "
        "TMDB does not always identify heroine and villain roles separately."
    )

    st.caption(
        "Movie information is retrieved from The Movie Database (TMDB)."
    )


# ==========================================
# MAIN HEADER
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
# API KEY CHECK
# ==========================================

if not API_KEY:
    st.error("TMDB_API_KEY is missing from Streamlit Secrets.")
    st.stop()


# ==========================================
# LANGUAGE SELECTION
# ==========================================

st.markdown(
    '<div class="section-heading">🌍 CHOOSE YOUR CINEMA</div>',
    unsafe_allow_html=True
)

language = st.radio(
    "Select Language",
    ["Telugu", "Hindi"],
    horizontal=True,
    key="cinema_language"
)


# ==========================================
# HERO SELECTION
# ==========================================

st.markdown(
    '<div class="section-heading">⭐ CHOOSE YOUR FAVOURITE HERO</div>',
    unsafe_allow_html=True
)

hero = st.selectbox(
    "Select Hero",
    HEROES[language],
    key="cinema_hero"
)


# ==========================================
# SHOW MOVIES BUTTON
# ==========================================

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
            "No matching movies found. TMDB may not contain "
            "complete filmography information."
        )

    else:
        movie_ids = [m["id"] for m in movies]

        if st.session_state.get("selected_movie_id") not in movie_ids:
            st.session_state["selected_movie_id"] = None

        st.markdown(
            f'<div class="section-heading">🎬 {active_language} MOVIES</div>',
            unsafe_allow_html=True
        )

        st.markdown(f"### ⭐ Movies of {active_hero}")

        st.caption(
            "Click a movie name to see its poster and full available details directly below it."
        )

        for movie in movies:

            title = movie.get("title") or movie.get("original_title") or "Title not listed"

            # Fetch a better year if the credit record has no date.
            year = get_movie_year(movie)

            selected = (
                st.session_state["selected_movie_id"] == movie["id"]
            )

            button_text = (
                f"⭐ {title} ({year})"
                if selected
                else f"🎬 {title} ({year})"
            )

            if st.button(
                button_text,
                key=f"movie_{movie['id']}",
                use_container_width=True
            ):
                st.session_state["selected_movie_id"] = movie["id"]
                st.rerun()

            # Details appear only under the selected movie.
            if st.session_state["selected_movie_id"] == movie["id"]:

                st.markdown(
                    '<div class="movie-detail-panel">',
                    unsafe_allow_html=True
                )

                st.markdown(
                    '<div class="movie-heading">🎥 SELECTED MOVIE</div>',
                    unsafe_allow_html=True
                )

                show_movie_details(movie, active_hero)

                st.markdown("</div>", unsafe_allow_html=True)


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="luxury-footer">
    <h3>👑 LANKE PRADEEP MOVIES 👑</h3>
    <p>Created by LANKE PRADEEP | AI & ML Project</p>
    <p>🎬 YOUR CINEMA. YOUR STARS. YOUR ENTERTAINMENT.</p>
</div>
""", unsafe_allow_html=True)
