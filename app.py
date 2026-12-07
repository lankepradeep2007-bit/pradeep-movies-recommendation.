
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
# HERO DATABASE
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
    "Naga Chaitanya": ["Naga Chaitanya Akkineni"],
    "Nagarjuna": ["Akkineni Nagarjuna", "Nagarjuna Akkineni"],
    "Balakrishna": ["Nandamuri Balakrishna", "NBK"],
    "Venkatesh": ["Venkatesh Daggubati"],
    "Kalyan Ram": ["Nandamuri Kalyan Ram"],
    "Sai Dharam Tej": ["Sai Dharam Tej", "Sai Durgha Tej"],
    "Bellamkonda Sreenivas": ["Bellamkonda Sai Sreenivas"],
    "Vaisshnav Tej": ["Panja Vaisshnav Tej"]
}

KNOWN_PERSON_IDS = {
    "Naga Chaitanya": 237052,
    "Nagarjuna": 149958,
    "Balakrishna": 150529
}

GENRES = {
    "Action": 28,
    "Adventure": 12,
    "Animation": 16,
    "Comedy": 35,
    "Crime": 80,
    "Documentary": 99,
    "Drama": 18,
    "Family": 10751,
    "Fantasy": 14,
    "History": 36,
    "Horror": 27,
    "Music": 10402,
    "Mystery": 9648,
    "Romance": 10749,
    "Science Fiction": 878,
    "Thriller": 53,
    "War": 10752,
    "Western": 37
}

# ==========================================
# SESSION STATE
# ==========================================

defaults = {
    "selected_movie": None,
    "profile_loaded": None,
    "hero_to_show": TELUGU_HEROES[0],
    "category_movies": [],
    "category_loaded": None,
    "hero_movies": [],
    "hero_movies_loaded": None,
    "last_language": None
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ==========================================
# CINEMATIC LUXURY GOLD DESIGN
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600;700;800&family=Poppins:wght@300;400;500;600;700&display=swap');

.stApp {
    background:
    radial-gradient(ellipse at top, #29200f 0%, #11100c 42%, #070707 100%);
    color: #f5ead0;
    font-family: 'Poppins', sans-serif;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1150px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    font-family: 'Cinzel', serif !important;
    color: #e8c77b !important;
}

.luxury-header {
    text-align: center;
    padding: 32px 12px;
    margin-bottom: 25px;
    border: 1px solid rgba(212,175,55,.6);
    border-radius: 20px;
    background: linear-gradient(135deg,#30230e,#090909);
    box-shadow: 0 0 25px rgba(212,175,55,.12);
}

.luxury-header h1 {
    font-size: clamp(27px,6vw,48px);
    font-weight: 800;
    letter-spacing: 2px;
    color: #f3d58a !important;
    text-shadow: 0 0 18px rgba(212,175,55,.35);
}

.luxury-header p {
    color: #d6c49b;
    letter-spacing: 2px;
    font-size: 13px;
}

.gold-line {
    width: 110px;
    height: 2px;
    background: linear-gradient(90deg,transparent,#d4af37,transparent);
    margin: 14px auto;
}

.section-title {
    font-family: 'Cinzel',serif;
    font-size: clamp(21px,4vw,29px);
    color: #edcf87;
    border-bottom: 1px solid rgba(212,175,55,.4);
    padding: 12px 0;
    margin: 20px 0;
}

/* CINEMATIC NAVIGATION */

div[data-testid="stRadio"] > label {
    color: #e7d5a8 !important;
    font-weight: 600;
}

div[data-testid="stRadio"] div[role="radiogroup"] {
    display: flex;
    flex-wrap: wrap;
    gap: 9px;
    padding: 10px;
    background: linear-gradient(135deg,#211a0d,#090909);
    border: 1px solid rgba(212,175,55,.55);
    border-radius: 15px;
    box-shadow: 0 0 18px rgba(212,175,55,.10);
}

div[data-testid="stRadio"] div[role="radiogroup"] label {
    background: #15120c;
    border: 1px solid rgba(212,175,55,.35);
    border-radius: 10px;
    padding: 8px 15px;
    color: #e7d5a8 !important;
    transition: .2s;
}

div[data-testid="stRadio"] div[role="radiogroup"] label:has(input:checked) {
    background: linear-gradient(135deg,#d7b65c,#9c7626);
    border: 1px solid #f0d58b;
    color: #100d07 !important;
    box-shadow: 0 0 14px rgba(212,175,55,.25);
}

div[data-testid="stSelectbox"] label {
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
    min-height: 43px;
    background: linear-gradient(135deg,#d7b65c,#9c7626);
    color: #100d07 !important;
    border: 1px solid #f0d58b;
    border-radius: 10px;
    font-weight: 700;
    transition: .2s;
}

.stButton > button:hover {
    background: linear-gradient(135deg,#f4d98c,#c49a3d);
    box-shadow: 0 0 15px rgba(212,175,55,.35);
}

.movie-card {
    background: linear-gradient(145deg,#211b10,#100e0a);
    border: 1px solid rgba(212,175,55,.4);
    border-radius: 12px;
    padding: 12px;
    margin: 5px 0;
    color: #f4e4bd;
}

.movie-detail {
    background: linear-gradient(145deg,#211b10,#0c0b08);
    border: 1px solid #c6a34a;
    border-radius: 15px;
    padding: 16px;
    margin: 10px 0 25px;
}

div[data-testid="stMetric"] {
    background: #17130b;
    border: 1px solid rgba(212,175,55,.4);
    border-radius: 10px;
    padding: 10px;
}

div[data-testid="stMetricLabel"] {
    color: #c9b477 !important;
}

div[data-testid="stMetricValue"] {
    color: #f0d58b !important;
}

.luxury-footer {
    text-align: center;
    padding: 25px 10px;
    margin-top: 40px;
    border-top: 1px solid rgba(212,175,55,.4);
    color: #bca979;
    font-size: 12px;
}

hr {
    border-color: rgba(212,175,55,.25);
}

#MainMenu, footer {
    visibility: hidden;
}

@media(max-width:600px) {
    .block-container {
        padding-left: 12px;
        padding-right: 12px;
    }

    .luxury-header {
        padding: 24px 10px;
    }

    div[data-testid="stRadio"] div[role="radiogroup"] {
        gap: 5px;
        padding: 7px;
    }

    div[data-testid="stRadio"] div[role="radiogroup"] label {
        padding: 7px 10px;
    }
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# TMDB API
# ==========================================

@st.cache_data(ttl=3600, show_spinner=False)
def api_get(endpoint, params=None):
    if not API_KEY:
        return {}

    params = dict(params or {})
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


def get_year(movie):
    date = movie.get("release_date", "")
    return date[:4] if len(date) >= 4 else "Year unavailable"


def movie_language(language):
    return "te" if language == "Telugu" else "hi"


# ==========================================
# SEARCH PERSON
# ==========================================

@st.cache_data(ttl=86400, show_spinner=False)
def search_person(name):
    if name in KNOWN_PERSON_IDS:
        return KNOWN_PERSON_IDS[name]

    names = [name] + HERO_ALIASES.get(name, [])

    for search_name in names:
        data = api_get("/search/person", {"query": search_name})
        results = data.get("results", [])

        if results:
            exact = [
                p for p in results
                if p.get("name", "").lower() == search_name.lower()
            ]
            return (exact[0] if exact else results[0]).get("id")

    return None


# ==========================================
# HERO FILMOGRAPHY
# ==========================================

@st.cache_data(ttl=86400, show_spinner=False)
def get_hero_movies(name, language):
    person_id = search_person(name)

    if not person_id:
        return [], None

    data = api_get(
        f"/person/{person_id}/movie_credits",
        {"language": "en-US"}
    )

    credits = data.get("cast", [])

    movies = [
        m for m in credits
        if m.get("original_language") == language
        and m.get("title")
        and not m.get("video", False)
    ]

    unique = {m["id"]: m for m in movies}
    movies = list(unique.values())

    movies.sort(
        key=lambda m: m.get("release_date") or "",
        reverse=True
    )

    return movies, person_id


# ==========================================
# CATEGORY MOVIES
# ==========================================

@st.cache_data(ttl=1800, show_spinner=False)
def discover_movies(language, genre_id):
    data = api_get(
        "/discover/movie",
        {
            "language": "en-US",
            "with_original_language": language,
            "with_genres": genre_id,
            "sort_by": "popularity.desc",
            "include_adult": False
        }
    )

    return data.get("results", [])


# ==========================================
# MOVIE DETAILS
# ==========================================

@st.cache_data(ttl=86400, show_spinner=False)
def get_movie_details(movie_id):
    return api_get(
        f"/movie/{movie_id}",
        {"append_to_response": "credits"}
    )


def money(value):
    return "$" + format(value, ",") if value else "Not listed"


def show_movie_details(movie_id):
    details = get_movie_details(movie_id)

    if not details or not details.get("id"):
        st.warning("Movie details are unavailable right now.")
        return

    credits = details.get("credits", {})
    cast = credits.get("cast", [])
    crew = credits.get("crew", [])

    st.markdown(
        '<div class="gold-line"></div>',
        unsafe_allow_html=True
    )

    # Backdrop appears only after clicking VIEW DETAILS
    if details.get("backdrop_path"):
        st.image(
            BACKDROP_URL + details["backdrop_path"],
            use_container_width=True
        )

    st.markdown(
        f'<div class="movie-detail"><h2>{html.escape(details.get("title") or "Movie Details")}</h2></div>',
        unsafe_allow_html=True
    )

    left, right = st.columns([1, 1.7])

    with left:
        if details.get("poster_path"):
            st.image(
                IMAGE_URL + details["poster_path"],
                use_container_width=True
            )
        else:
            st.info("Poster unavailable.")

    with right:
        rating = details.get("vote_average") or 0

        st.metric("TMDB Rating", f"⭐ {rating:.1f}/10")

        st.write(
            "**Release date:**",
            details.get("release_date") or "Not listed"
        )

        st.write("**Year:**", get_year(details))

        st.write(
            "**Runtime:**",
            f"{details['runtime']} minutes"
            if details.get("runtime") else "Not listed"
        )

        st.write(
            "**Status:**",
            details.get("status") or "Not listed"
        )

        st.write(
            "**Original title:**",
            details.get("original_title") or "Not listed"
        )

        genres = ", ".join(
            g["name"] for g in details.get("genres", [])
        )

        st.write("**Genres:**", genres or "Not listed")

        countries = ", ".join(
            c["name"] for c in details.get("production_countries", [])
        )

        st.write("**Countries:**", countries or "Not listed")

    st.markdown("### ✨ Story")

    st.write(
        details.get("overview") or "Story information not available."
    )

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

    music = [
        p["name"] for p in crew
        if p.get("job") in ["Original Music Composer", "Music"]
    ]

    st.markdown("### 🎬 Crew")

    c1, c2 = st.columns(2)

    with c1:
        st.write("**Director**")
        st.write(", ".join(dict.fromkeys(directors)) or "Not listed")

        st.write("**Writers**")
        st.write(", ".join(dict.fromkeys(writers)) or "Not listed")

    with c2:
        st.write("**Producers**")
        st.write(", ".join(dict.fromkeys(producers)) or "Not listed")

        st.write("**Music**")
        st.write(", ".join(dict.fromkeys(music)) or "Not listed")

    st.markdown("### 🌟 Cast and Characters")

    if cast:
        for person in cast[:20]:
            st.write(
                f"• **{person.get('name', 'Unknown')}** — "
                f"{person.get('character') or 'Role not listed'}"
            )
    else:
        st.write("Cast information unavailable.")

    st.markdown("### 💰 Box Office")

    b1, b2 = st.columns(2)

    with b1:
        st.metric("Budget", money(details.get("budget")))

    with b2:
        st.metric("Revenue", money(details.get("revenue")))

    languages = ", ".join(
        x.get("english_name", "")
        for x in details.get("spoken_languages", [])
        if x.get("english_name")
    )

    st.write("**Spoken languages:**", languages or "Not listed")

    st.markdown(
        '<div class="gold-line"></div>',
        unsafe_allow_html=True
    )


# ==========================================
# MOVIE LIST
# NO POSTERS UNTIL VIEW DETAILS IS CLICKED
# ==========================================

def show_movies(movies, key_prefix):

    if not movies:
        st.info("No matching movies found in TMDB.")
        return

    st.write(f"**{len(movies)} movies found**")

    for index, movie in enumerate(movies):

        movie_id = movie.get("id")

        if not movie_id:
            continue

        title = movie.get("title") or "Untitled"
        year = get_year(movie)
        rating = movie.get("vote_average") or 0

        with st.container(border=True):

            st.markdown(
                f"### 🎬 {html.escape(title)}"
            )

            st.write(f"📅 **Year:** {year}")

            st.write(f"⭐ **Rating:** {rating:.1f}/10")

            if st.button(
                "VIEW DETAILS",
                key=f"{key_prefix}_{movie_id}_{index}"
            ):

                if st.session_state.selected_movie == movie_id:
                    st.session_state.selected_movie = None
                else:
                    st.session_state.selected_movie = movie_id

                st.rerun()

            # Only the selected movie opens its poster and details
            if st.session_state.selected_movie == movie_id:
                show_movie_details(movie_id)


# ==========================================
# MAIN HEADER
# ==========================================

st.markdown("""
<div class="luxury-header">
    <div style="color:#c5a65a;letter-spacing:3px;font-size:11px;">
        THE ULTIMATE CINEMA EXPERIENCE
    </div>

    <h1>LANKE PRADEEP MOVIES</h1>

    <div class="gold-line"></div>

    <p>DISCOVER • EXPLORE • ENJOY</p>

    <div style="color:#bca979;font-size:12px;">
        TELUGU CINEMA | HINDI CINEMA
    </div>
</div>
""", unsafe_allow_html=True)


if not API_KEY:
    st.error("TMDB API key not found. Check Streamlit Secrets.")
    st.stop()


# ==========================================
# LANGUAGE SELECTOR
# ==========================================

language_choice = st.radio(
    "SELECT CINEMA LANGUAGE",
    ["Telugu", "Hindi"],
    horizontal=True,
    key="language_choice"
)

language_code = movie_language(language_choice)


if st.session_state.last_language != language_code:

    st.session_state.selected_movie = None
    st.session_state.last_language = language_code

    st.session_state.category_movies = []
    st.session_state.category_loaded = None

    st.session_state.hero_movies = []
    st.session_state.hero_movies_loaded = None

    st.session_state.profile_loaded = None


# ==========================================
# CINEMATIC NAVIGATION
# ==========================================

st.markdown(
    '<div class="section-title">✦ EXPLORE CINEMA ✦</div>',
    unsafe_allow_html=True
)

pages = [
    "🏠 HOME",
    "🎭 HEROES",
    "🎬 CATEGORIES"
]

selected_page = st.radio(
    "CINEMATIC NAVIGATION",
    pages,
    horizontal=True,
    label_visibility="collapsed",
    key="cinematic_navigation"
)


# ==========================================
# HOME
# ==========================================

if selected_page == "🏠 HOME":

    st.markdown(
        '<div class="section-title">✦ WELCOME TO YOUR CINEMA ✦</div>',
        unsafe_allow_html=True
    )


# ==========================================
# HEROES
# ==========================================

elif selected_page == "🎭 HEROES":

    st.markdown(
        '<div class="section-title">✦ HERO PROFILES ✦</div>',
        unsafe_allow_html=True
    )

    heroes = (
        TELUGU_HEROES
        if language_choice == "Telugu"
        else HINDI_HEROES
    )

    default_hero = st.session_state.get(
        "hero_to_show",
        heroes[0]
    )

    if default_hero not in heroes:
        default_hero = heroes[0]

    selected_hero = st.selectbox(
        "SELECT YOUR FAVOURITE HERO",
        heroes,
        index=heroes.index(default_hero),
        key="profile_hero"
    )

    if st.button("✦ VIEW HERO PROFILE ✦"):

        st.session_state.hero_to_show = selected_hero
        st.session_state.profile_loaded = selected_hero
        st.session_state.selected_movie = None
        st.session_state.hero_movies_loaded = None

        st.rerun()

    if st.session_state.profile_loaded == selected_hero:

        person_id = search_person(selected_hero)

        if person_id:

            person = api_get(
                f"/person/{person_id}",
                {"language": "en-US"}
            )

            st.markdown("### ⭐ " + selected_hero)

            p1, p2 = st.columns([1, 2])

            with p1:
                if person.get("profile_path"):
                    st.image(
                        IMAGE_URL + person["profile_path"],
                        use_container_width=True
                    )

            with p2:

                st.write(
                    "**Name:**",
                    person.get("name", selected_hero)
                )

                st.write(
                    "**Known for:**",
                    person.get("known_for_department", "Not listed")
                )

                st.write(
                    "**Birthday:**",
                    person.get("birthday") or "Not listed"
                )

                st.write(
                    "**Place of birth:**",
                    person.get("place_of_birth") or "Not listed"
                )

                st.write(
                    "**Biography:**",
                    person.get("biography") or "Biography unavailable."
                )

            st.markdown("### 🎬 FILMOGRAPHY")

            if st.session_state.hero_movies_loaded != (
                selected_hero,
                language_code
            ):

                with st.spinner("Loading hero movies..."):

                    movies, person_id = get_hero_movies(
                        selected_hero,
                        language_code
                    )

                st.session_state.hero_movies = movies

                st.session_state.hero_movies_loaded = (
                    selected_hero,
                    language_code
                )

            show_movies(
                st.session_state.hero_movies,
                "hero"
            )

        else:
            st.warning("Hero profile not found in TMDB.")


# ==========================================
# CATEGORIES
# ==========================================

elif selected_page == "🎬 CATEGORIES":

    st.markdown(
        '<div class="section-title">✦ MOVIE CATEGORIES ✦</div>',
        unsafe_allow_html=True
    )

    selected_genre = st.selectbox(
        "SELECT MOVIE CATEGORY",
        list(GENRES.keys()),
        key="selected_genre"
    )

    if st.button("✦ EXPLORE CATEGORY ✦"):

        st.session_state.selected_movie = None

        with st.spinner("Finding movies..."):

            results = discover_movies(
                language_code,
                GENRES[selected_genre]
            )

        st.session_state.category_movies = results

        st.session_state.category_loaded = (
            selected_genre,
            language_code
        )

    if st.session_state.category_loaded:

        loaded_genre, loaded_language = (
            st.session_state.category_loaded
        )

        if loaded_language == language_code:

            st.markdown(
                f"### 🎬 {loaded_genre} MOVIES"
            )

            show_movies(
                st.session_state.category_movies,
                "genre"
            )


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="luxury-footer">

    <div class="gold-line"></div>

    <div style="font-family:Cinzel,serif;color:#e8c77b;font-size:19px;">
        LANKE PRADEEP MOVIES
    </div>

    <p>YOUR CINEMA • YOUR EXPERIENCE</p>

    <p>Created by LANKE PRADEEP| AI & ML Project</p>

    <p>Powered by TMDB</p>

</div>
""", unsafe_allow_html=True)
