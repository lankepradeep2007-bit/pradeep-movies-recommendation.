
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
        "Prabhas",
        "Allu Arjun",
        "Jr NTR",
        "Ram Charan",
        "Mahesh Babu",
        "Pawan Kalyan",
        "Chiranjeevi",
        "Nani",
        "Vijay Deverakonda",
        "Ravi Teja",
        "Nagarjuna",
        "Venkatesh",
        "Ram Pothineni",
        "Naga Chaitanya",
        "Balakrishna"
    ],

    "Hindi": [
        "Shah Rukh Khan",
        "Salman Khan",
        "Aamir Khan",
        "Hrithik Roshan",
        "Akshay Kumar",
        "Ranbir Kapoor",
        "Ranveer Singh",
        "Ajay Devgn",
        "Varun Dhawan",
        "Tiger Shroff",
        "Kartik Aaryan",
        "Shahid Kapoor",
        "Saif Ali Khan",
        "Sanjay Dutt"
    ]
}

LANG_CODES = {
    "Telugu": "te",
    "Hindi": "hi"
}

# ==========================================
# ALTERNATIVE HERO NAMES
# ==========================================

HERO_ALIASES = {
    "Naga Chaitanya": [
        "Naga Chaitanya",
        "Naga Chaitanya Akkineni"
    ],

    "Nagarjuna": [
        "Nagarjuna",
        "Nagarjuna Akkineni",
        "Akkineni Nagarjuna"
    ],

    "Balakrishna": [
        "Balakrishna",
        "Nandamuri Balakrishna",
        "Nandamuri Balakrishna"
    ],

    "Jr NTR": [
        "Jr NTR",
        "N. T. Rama Rao Jr.",
        "NTR"
    ],

    "Ram Pothineni": [
        "Ram Pothineni",
        "Ram"
    ]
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
    color: #ffffff;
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
    box-shadow:
        0 0 16px #8c39ff,
        inset 0 0 30px rgba(255, 183, 54, 0.12);
    margin-bottom: 22px;
}

.header-decoration {
    font-size: 29px;
    margin-bottom: 4px;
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
    color: #ffffff;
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
    box-shadow: 0 0 12px rgba(175, 65, 255, 0.55);
    margin: 5px 0 18px;
}

.telugu-banner {
    background: linear-gradient(110deg, #37104f, #190b38, #7a2c16);
}

.hindi-banner {
    background: linear-gradient(110deg, #10264c, #101038, #174c82);
}

.banner-icon {
    font-size: 30px;
}

.cinema-banner h2 {
    color: #ffd34f;
    font-size: clamp(19px, 3vw, 27px);
    font-weight: 1000;
    margin: 4px 0;
}

.cinema-banner p {
    color: white;
    font-size: 14px;
    margin: 0;
}

.section-heading {
    color: #ffd34f;
    font-size: 25px;
    font-weight: 1000;
    margin: 20px 0 10px;
    text-shadow: 0 0 10px rgba(255, 194, 54, .25);
}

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

.stButton > button {
    background: linear-gradient(110deg, #32105f, #19133e);
    color: #ffffff;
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
    background: linear-gradient(100deg, #ffb52e, #ffe477);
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
        radial-gradient(circle at 100% 100%, #201653, transparent 50%),
        linear-gradient(145deg, #170b32, #10152d);
    border: 2px solid #ffb72e;
    border-radius: 17px;
    padding: 15px;
    box-shadow: 0 0 14px rgba(255, 175, 35, .35);
    margin: 8px 0 20px;
}

.movie-heading {
    color: #ffd34f;
    font-size: 25px;
    font-weight: 1000;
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
}

.luxury-footer p {
    color: #ffffff;
    font-size: 13px;
}

@media screen and (max-width: 700px) {

    .block-container {
        padding: 8px 10px 25px;
    }

    .luxury-header {
        padding: 23px 7px;
    }

    .brand-title {
        font-size: clamp(25px, 7.5vw, 38px);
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
        margin-bottom: 12px;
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
# IMPROVED HERO SEARCH
# ==========================================

@st.cache_data(ttl=86400)
def search_person(hero_name):

    search_names = HERO_ALIASES.get(
        hero_name,
        [hero_name]
    )

    all_people = []

    for search_name in search_names:

        data = api_get(
            "/search/person",
            {
                "query": search_name,
                "language": "en-US",
                "include_adult": False
            }
        )

        people = data.get("results", [])

        if not people:
            continue

        all_people.extend(people)

        for person in people:

            names = [
                person.get("name", ""),
                person.get("original_name", "")
            ]

            if any(
                name.lower().strip() == search_name.lower().strip()
                for name in names
            ):
                return person

    if not all_people:
        return None

    # Prefer actors with the highest popularity.
    actors = [
        person for person in all_people
        if person.get("known_for_department") == "Acting"
    ]

    candidates = actors if actors else all_people

    return max(
        candidates,
        key=lambda person: person.get("popularity", 0)
    )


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

        movie_language = movie.get("original_language")

        # Keep the requested language.
        # Do not reject a record only because language is missing.
        if movie_language and movie_language != language_code:
            continue

        character = (movie.get("character") or "").lower()

        # Exclude self and voice-only appearances.
        if "voice" in character:
            continue

        if character in ["self", "himself", "herself"]:
            continue

        seen.add(movie_id)
        results.append(movie)

    results.sort(
        key=lambda movie: movie.get("release_date") or "",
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
# RELEASE DATE FALLBACK
# ==========================================

@st.cache_data(ttl=86400)
def get_release_dates(movie_id):

    return api_get(
        f"/movie/{movie_id}/release_dates"
    )


def get_best_release_date(movie, details):

    date = movie.get("release_date")

    if date:
        return date

    date = details.get("release_date")

    if date:
        return date

    data = get_release_dates(movie["id"])

    countries = data.get("results", [])

    countries.sort(
        key=lambda item: (
            0 if item.get("iso_3166_1") == "IN" else 1
        )
    )

    for country in countries:

        for release in country.get("release_dates", []):

            date = release.get("release_date", "")

            if date:
                return date[:10]

    return ""


# ==========================================
# DISPLAY MOVIE DETAILS
# ==========================================

def show_movie_details(movie, hero):

    details = get_movie_details(movie["id"])

    if not details or not details.get("id"):
        st.warning("Movie details are unavailable in TMDB.")
        return

    credits = details.get("credits", {})

    cast = credits.get("cast", [])
    crew = credits.get("crew", [])

    title = (
        details.get("title")
        or details.get("original_title")
        or "Title not listed"
    )

    original_title = details.get("original_title")
    tagline = details.get("tagline")

    overview = details.get("overview")

    release_date = get_best_release_date(movie, details)

    year = (
        release_date[:4]
        if release_date
        else "Not listed in TMDB"
    )

    poster = details.get("poster_path")
    backdrop = details.get("backdrop_path")

    # BACKDROP

    if backdrop:
        st.image(
            BACKDROP_URL + backdrop,
            use_container_width=True
        )

    st.markdown(
        f'<div class="movie-heading">🎥 {html.escape(title)}</div>',
        unsafe_allow_html=True
    )

    if tagline:
        st.markdown(f"*{tagline}*")

    # POSTER

    if poster:
        st.image(
            IMAGE_URL + poster,
            width=280
        )
    else:
        st.info("Poster not listed in TMDB.")

    # STORY

    st.markdown("### 📖 Movie Story")

    if overview:
        st.write(overview)
    else:
        st.info("Story not listed in TMDB.")

    # MOVIE INFORMATION

    st.markdown("### 📋 Movie Information")

    runtime = details.get("runtime")
    rating = details.get("vote_average")
    votes = details.get("vote_count")
    status = details.get("status")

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

    col1, col2 = st.columns(2)

    with col1:

        st.write(
            "📅 **Release Date:**",
            release_date or "Not listed in TMDB"
        )

        st.write(
            "🗓️ **Release Year:**",
            year
        )

        st.write(
            "⏱️ **Runtime:**",
            f"{runtime} minutes" if runtime else "Not listed in TMDB"
        )

        st.write(
            "⭐ **Rating:**",
            f"{rating}/10" if rating is not None else "Not listed in TMDB"
        )

        st.write(
            "🗳️ **Rating Votes:**",
            votes if votes is not None else "Not listed in TMDB"
        )

    with col2:

        st.write(
            "🎞️ **Status:**",
            status or "Not listed in TMDB"
        )

        st.write(
            "🎭 **Genres:**",
            ", ".join(genres) if genres else "Not listed in TMDB"
        )

        st.write(
            "🌍 **Countries:**",
            ", ".join(countries) if countries else "Not listed in TMDB"
        )

        st.write(
            "🗣️ **Languages:**",
            ", ".join(languages) if languages else "Not listed in TMDB"
        )

        st.write(
            "🎬 **Original Title:**",
            original_title or "Not listed in TMDB"
        )

    # PRODUCTION

    st.markdown("### 💰 Production Information")

    budget = details.get("budget")
    revenue = details.get("revenue")

    money1, money2 = st.columns(2)

    with money1:
        st.write(
            "💵 **Budget:**",
            f"${budget:,}" if budget else "Not listed in TMDB"
        )

    with money2:
        st.write(
            "💰 **Box Office:**",
            f"${revenue:,}" if revenue else "Not listed in TMDB"
        )

    # DIRECTOR

    st.markdown("### 🎬 Director")

    directors = list(dict.fromkeys(
        person.get("name")
        for person in crew
        if person.get("job") == "Director"
        and person.get("name")
    ))

    if directors:
        st.write(", ".join(directors))
    else:
        st.info("Director not listed in TMDB.")

    # WRITERS

    st.markdown("### ✍️ Writers")

    writers = list(dict.fromkeys(
        person.get("name")
        for person in crew
        if person.get("job") in [
            "Writer",
            "Screenplay",
            "Story"
        ]
        and person.get("name")
    ))

    if writers:
        st.write(", ".join(writers))
    else:
        st.info("Writer information not listed in TMDB.")

    # PRODUCERS

    st.markdown("### 🎥 Producers")

    producers = list(dict.fromkeys(
        person.get("name")
        for person in crew
        if person.get("job") == "Producer"
        and person.get("name")
    ))

    if producers:
        st.write(", ".join(producers))
    else:
        st.info("Producer information not listed in TMDB.")

    # MUSIC

    st.markdown("### 🎵 Music Department")

    music_people = list(dict.fromkeys(
        person.get("name")
        for person in crew
        if person.get("job") in [
            "Original Music Composer",
            "Music",
            "Music Director"
        ]
        and person.get("name")
    ))

    if music_people:
        st.write(", ".join(music_people))
    else:
        st.info("Music information not listed in TMDB.")

    # HERO

    st.markdown("### ⭐ Hero Details")

    st.write("**Hero:**", hero)

    character = movie.get("character")

    person = search_person(hero)

    if not character and person:

        for actor in cast:

            if actor.get("id") == person.get("id"):
                character = actor.get("character")
                break

    st.write(
        "**Character:**",
        character or "Not listed in TMDB"
    )

    # MAIN CAST

    st.markdown("### 👥 Main Cast")

    if cast:

        for actor in cast[:20]:

            actor_name = actor.get("name") or "Name not listed"

            actor_character = (
                actor.get("character")
                or "Character not listed"
            )

            st.write(
                f"**{actor_name}** — {actor_character}"
            )

    else:
        st.info("Cast information not listed in TMDB.")

    st.caption(
        "Cast and crew information is based on TMDB records. "
        "TMDB does not always identify heroine and villain roles separately."
    )

    st.caption(
        "Movie information provided by The Movie Database (TMDB)."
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

        movies = get_hero_movies(
            active_hero,
            active_language
        )

    if not movies:

        st.warning(
            "No matching movies found. "
            "TMDB may not contain credits for this hero. "
            "Try refreshing or selecting the hero again."
        )

    else:

        movie_ids = [
            movie["id"]
            for movie in movies
        ]

        if st.session_state.get("selected_movie_id") not in movie_ids:
            st.session_state["selected_movie_id"] = None

        st.markdown(
            f'<div class="section-heading">🎬 {active_language} MOVIES</div>',
            unsafe_allow_html=True
        )

        st.markdown(f"### ⭐ Movies of {active_hero}")

        st.caption(
            "Select a  movie to see its poster and available details directly below it."
        )

        for movie in movies:

            title = (
                movie.get("title")
                or movie.get("original_title")
                or "Title not listed"
            )

            release = movie.get("release_date") or ""

            year = (
                release[:4]
                if len(release) >= 4
                else "Year not listed"
            )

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

            # DETAILS DIRECTLY BELOW SELECTED MOVIE

            if st.session_state["selected_movie_id"] == movie["id"]:

                st.markdown(
                    '<div class="movie-detail-panel">',
                    unsafe_allow_html=True
                )

                st.markdown(
                    '<div class="movie-heading">🎥 SELECTED MOVIE</div>',
                    unsafe_allow_html=True
                )

                show_movie_details(
                    movie,
                    active_hero
                )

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
