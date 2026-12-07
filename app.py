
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

def get_api_key():
    try:
        return st.secrets["TMDB_API_KEY"]
    except Exception:
        return os.environ.get("TMDB_API_KEY", "")

API_KEY = get_api_key()

# ==========================================
# ALL 44 HEROES
# ==========================================

TELUGU_HEROES = [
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
    "Balakrishna",
    "Sumanth",
    "Tarun",
    "Manchu Manoj",
    "Manchu Vishnu",
    "Gopichand",
    "Nithiin",
    "Sharwanand",
    "Nikhil Siddhartha",
    "Adivi Sesh",
    "Varun Tej",
    "Sai Dharam Tej",
    "Vaisshnav Tej",
    "Bellamkonda Sreenivas",
    "Sudheer Babu",
    "Kalyan Ram"
]

HINDI_HEROES = [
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

HERO_ALIASES = {
    "Jr NTR": ["N. T. Rama Rao Jr.", "Jr. NTR", "NTR"],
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

# ==========================================
# KNOWN CAMEO / NON-LEAD EXCLUSIONS
# ==========================================

# Titles are compared without case sensitivity.
# Add more verified cameo titles here when needed.

EXCLUDED_MOVIES_BY_HERO = {
    "Prabhas": {
        "mirai",
        "kannappa"
    }
}

# ==========================================
# GENRES
# ==========================================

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
    "watchlist": {},
    "selected_movie": None,
    "page": "Home",
    "profile_loaded": None,
    "hero_to_show": None
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ==========================================
# LUXURY GOLD DESIGN
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600;700;800&family=Poppins:wght@300;400;500;600;700&display=swap');

.stApp {
    background: radial-gradient(
        ellipse at top,
        #29200f 0%,
        #11100c 42%,
        #070707 100%
    );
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

div[data-testid="stSelectbox"] label,
div[data-testid="stTextInput"] label,
div[data-testid="stRadio"] label {
    color: #e7d5a8 !important;
    font-weight: 600;
}

div[data-testid="stSelectbox"] > div > div,
div[data-testid="stTextInput"] input {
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
# PERSON SEARCH
# ==========================================

@st.cache_data(ttl=86400, show_spinner=False)
def search_person(name):
    if name in KNOWN_PERSON_IDS:
        return KNOWN_PERSON_IDS[name]

    names = [name] + HERO_ALIASES.get(name, [])

    for search_name in names:
        data = api_get(
            "/search/person",
            {"query": search_name}
        )

        results = data.get("results", [])

        if results:
            exact = [
                p for p in results
                if p.get("name", "").casefold()
                == search_name.casefold()
            ]

            person = exact[0] if exact else results[0]
            return person.get("id")

    return None

# ==========================================
# STRICT MAIN-ROLE FILTER
# ==========================================

def is_main_hero_credit(movie, hero_name):
    title = (movie.get("title") or "").strip().casefold()

    # Exclude manually verified non-lead appearances.
    excluded = EXCLUDED_MOVIES_BY_HERO.get(hero_name, set())

    if title in excluded:
        return False

    # TMDB cast order: lower number generally means
    # higher billing in the cast list.
    order = movie.get("order")

    if order is None:
        return False

    try:
        order = int(order)
    except (TypeError, ValueError):
        return False

    # Keep only the first three billed cast positions.
    if order > 2:
        return False

    character = (movie.get("character") or "").casefold()

    # Exclude credits explicitly identified as voice-only,
    # cameo, or guest appearances.
    excluded_role_words = [
        "cameo",
        "guest appearance",
        "special appearance",
        "himself",
        "herself",
        "voice of"
    ]

    if any(word in character for word in excluded_role_words):
        return False

    return True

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
    movies = []

    for movie in credits:
        if movie.get("original_language") != language:
            continue

        if not movie.get("title"):
            continue

        if movie.get("video", False):
            continue

        if not is_main_hero_credit(movie, name):
            continue

        movies.append(movie)

    unique = {
        movie["id"]: movie
        for movie in movies
    }

    movies = list(unique.values())

    movies.sort(
        key=lambda movie: movie.get("release_date") or "",
        reverse=True
    )

    return movies, person_id

# ==========================================
# SEARCH / TRENDING / CATEGORIES
# ==========================================

@st.cache_data(ttl=1800, show_spinner=False)
def get_trending(language):
    data = api_get(
        "/trending/movie/week",
        {"language": "en-US"}
    )

    return [
        movie for movie in data.get("results", [])
        if movie.get("original_language") == language
    ]

@st.cache_data(ttl=1800, show_spinner=False)
def search_movies(query, language):
    data = api_get(
        "/search/movie",
        {
            "query": query,
            "language": "en-US",
            "include_adult": False
        }
    )

    return [
        movie for movie in data.get("results", [])
        if movie.get("original_language") == language
    ]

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
        st.warning("Movie details are unavailable.")
        return

    credits = details.get("credits", {})
    cast = credits.get("cast", [])
    crew = credits.get("crew", [])

    st.markdown('<div class="gold-line"></div>', unsafe_allow_html=True)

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
        st.write("**Release date:**", details.get("release_date") or "Not listed")
        st.write("**Year:**", get_year(details))
        st.write(
            "**Runtime:**",
            f"{details['runtime']} minutes"
            if details.get("runtime") else "Not listed"
        )
        st.write("**Status:**", details.get("status") or "Not listed")
        st.write("**Original title:**", details.get("original_title") or "Not listed")

        genres = ", ".join(
            genre["name"] for genre in details.get("genres", [])
        )
        st.write("**Genres:**", genres or "Not listed")

        countries = ", ".join(
            country["name"]
            for country in details.get("production_countries", [])
        )
        st.write("**Countries:**", countries or "Not listed")

    st.markdown("### ✨ Movie Story")
    st.write(details.get("overview") or "Story information unavailable.")

    directors = [
        person["name"] for person in crew
        if person.get("job") == "Director"
    ]

    writers = [
        person["name"] for person in crew
        if person.get("job") in ["Writer", "Screenplay", "Story"]
    ]

    producers = [
        person["name"] for person in crew
        if person.get("job") == "Producer"
    ]

    music = [
        person["name"] for person in crew
        if person.get("job") in ["Original Music Composer", "Music"]
    ]

    st.markdown("### 🎬 Movie Crew")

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

    for person in cast[:20]:
        st.write(
            f"• **{person.get('name', 'Unknown')}** — "
            f"{person.get('character') or 'Role not listed'}"
        )

    st.markdown("### 💰 Box Office")

    b1, b2 = st.columns(2)

    with b1:
        st.metric("Budget", money(details.get("budget")))

    with b2:
        st.metric("Revenue", money(details.get("revenue")))

    languages = ", ".join(
        item.get("english_name", "")
        for item in details.get("spoken_languages", [])
        if item.get("english_name")
    )

    st.write("**Spoken languages:**", languages or "Not listed")

    st.markdown('<div class="gold-line"></div>', unsafe_allow_html=True)

    if movie_id in st.session_state.watchlist:
        if st.button("★ REMOVE FROM WATCHLIST", key=f"remove_{movie_id}"):
            del st.session_state.watchlist[movie_id]
            st.rerun()
    else:
        if st.button("☆ ADD TO WATCHLIST", key=f"add_{movie_id}"):
            st.session_state.watchlist[movie_id] = {
                "id": movie_id,
                "title": details.get("title", "Unknown"),
                "poster_path": details.get("poster_path"),
                "release_date": details.get("release_date", "")
            }
            st.rerun()

# ==========================================
# DISPLAY MOVIE LIST
# ==========================================

def show_movies(movies, key_prefix):
    if not movies:
        st.info("No matching movies found in TMDB.")
        return

    st.write(f"**{len(movies)} movies found**")

    for index, movie in enumerate(movies):
        movie_id = movie.get("id")
        title = movie.get("title") or "Untitled"
        year = get_year(movie)

        st.markdown(
            f'<div class="movie-card">🎬 {html.escape(title)} | {year}</div>',
            unsafe_allow_html=True
        )

        a, b = st.columns([3, 1])

        with a:
            if st.button(
                "VIEW DETAILS",
                key=f"{key_prefix}_{movie_id}_{index}"
            ):
                st.session_state.selected_movie = (
                    None
                    if st.session_state.selected_movie == movie_id
                    else movie_id
                )
                st.rerun()

        with b:
            if movie_id in st.session_state.watchlist:
                st.write("★ Saved")
            elif st.button(
                "☆ Save",
                key=f"save_{key_prefix}_{movie_id}_{index}"
            ):
                st.session_state.watchlist[movie_id] = {
                    "id": movie_id,
                    "title": title,
                    "poster_path": movie.get("poster_path"),
                    "release_date": movie.get("release_date", "")
                }
                st.rerun()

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
# LANGUAGE SELECTION
# ==========================================

language_choice = st.radio(
    "SELECT CINEMA LANGUAGE",
    ["Telugu", "Hindi"],
    horizontal=True,
    key="language_choice"
)

language_code = movie_language(language_choice)

# ==========================================
# NAVIGATION
# ==========================================

st.markdown(
    '<div class="section-title">✦ EXPLORE CINEMA ✦</div>',
    unsafe_allow_html=True
)

pages = [
    "Home",
    "Search",
    "Trending",
    "Heroes",
    "Categories",
    "My Watchlist"
]

page = st.radio(
    "Navigation",
    pages,
    horizontal=True,
    label_visibility="collapsed",
    key="navigation"
)

# ==========================================
# HOME
# ==========================================

if page == "Home":

    st.markdown(
        '<div class="section-title">✦ WELCOME TO YOUR CINEMA ✦</div>',
        unsafe_allow_html=True
    )

    st.write(
        f"Explore Telugu and Hindi cinema. "
        f"Currently viewing: {language_choice} movies."
    )

    st.markdown("### 🔥 Trending Movies")

    with st.spinner("Loading trending movies..."):
        trending = get_trending(language_code)

    show_movies(trending[:10], "home")

    st.markdown("### 🎭 Favourite Heroes")

    heroes = TELUGU_HEROES if language_choice == "Telugu" else HINDI_HEROES

    selected_hero = st.selectbox(
        "Choose your hero",
        heroes,
        key="home_hero"
    )

    if st.button("EXPLORE HERO FILMOGRAPHY"):
        st.session_state.hero_to_show = selected_hero
        st.session_state.page = "Heroes"
        st.session_state.profile_loaded = selected_hero
        st.rerun()

# ==========================================
# SEARCH
# ==========================================

elif page == "Search":

    st.markdown(
        '<div class="section-title">✦ SMART MOVIE SEARCH ✦</div>',
        unsafe_allow_html=True
    )

    query = st.text_input(
        "Enter movie name",
        placeholder="Search your favourite movie..."
    )

    if st.button("SEARCH MOVIES") and query.strip():
        with st.spinner("Searching..."):
            results = search_movies(query.strip(), language_code)

        show_movies(results, "search")

# ==========================================
# TRENDING
# ==========================================

elif page == "Trending":

    st.markdown(
        '<div class="section-title">✦ TRENDING MOVIES ✦</div>',
        unsafe_allow_html=True
    )

    with st.spinner("Loading trending movies..."):
        trending = get_trending(language_code)

    show_movies(trending, "trending")

# ==========================================
# HERO PROFILES
# ==========================================

elif page == "Heroes":

    st.markdown(
        '<div class="section-title">✦ HERO PROFILES ✦</div>',
        unsafe_allow_html=True
    )

    heroes = TELUGU_HEROES if language_choice == "Telugu" else HINDI_HEROES

    default_hero = st.session_state.get("hero_to_show")

    if default_hero not in heroes:
        default_hero = heroes[0]

    selected_hero = st.selectbox(
        "Select your favourite hero",
        heroes,
        index=heroes.index(default_hero),
        key="profile_hero"
    )

    if st.button("VIEW HERO PROFILE"):
        st.session_state.profile_loaded = selected_hero
        st.session_state.hero_to_show = selected_hero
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
                st.write("**Name:**", person.get("name", selected_hero))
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

            st.markdown("### 🎬 Main Hero Filmography")

            with st.spinner("Finding main-role movies..."):
                movies, person_id = get_hero_movies(
                    selected_hero,
                    language_code
                )

            show_movies(movies, "hero")

            st.caption(
                "Filmography uses TMDB cast billing order and known exclusions. "
                "Some co-lead films or incorrectly catalogued credits may be missed."
            )

        else:
            st.warning("Hero profile not found in TMDB.")

# ==========================================
# CATEGORIES
# ==========================================

elif page == "Categories":

    st.markdown(
        '<div class="section-title">✦ MOVIE CATEGORIES ✦</div>',
        unsafe_allow_html=True
    )

    selected_genre = st.selectbox(
        "Choose movie category",
        list(GENRES.keys())
    )

    if st.button("EXPLORE CATEGORY"):
        with st.spinner("Finding movies..."):
            results = discover_movies(
                language_code,
                GENRES[selected_genre]
            )

        show_movies(results, "genre")

# ==========================================
# WATCHLIST
# ==========================================

elif page == "My Watchlist":

    st.markdown(
        '<div class="section-title">✦ MY WATCHLIST ✦</div>',
        unsafe_allow_html=True
    )

    if not st.session_state.watchlist:
        st.info("Your watchlist is empty. Save movies to see them here.")
    else:
        for movie_id, movie in list(st.session_state.watchlist.items()):

            st.markdown(
                f'<div class="movie-card">★ {html.escape(movie["title"])} | {movie.get("release_date", "")[:4]}</div>',
                unsafe_allow_html=True
            )

            a, b = st.columns([3, 1])

            with a:
                if st.button("VIEW DETAILS", key=f"watch_{movie_id}"):
                    st.session_state.selected_movie = movie_id
                    st.rerun()

            with b:
                if st.button("REMOVE", key=f"delete_{movie_id}"):
                    del st.session_state.watchlist[movie_id]
                    st.rerun()

            if st.session_state.selected_movie == movie_id:
                show_movie_details(movie_id)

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
