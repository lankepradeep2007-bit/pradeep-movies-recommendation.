
import streamlit as st
import requests

# =========================================================
# LANKE PRADEEP MOVIES - COMPLETE APP
# =========================================================

st.set_page_config(
    page_title="LANKE PRADEEP MOVIES",
    page_icon="🎬",
    layout="wide"
)

# -------------------- TMDB API ---------------------------

BASE_URL = "https://api.themoviedb.org/3"
IMAGE_URL = "https://image.tmdb.org/t/p/"

try:
    API_KEY = st.secrets["TMDB_API_KEY"]
except Exception:
    API_KEY = ""

if not API_KEY:
    st.error("TMDB API key not found. Add TMDB_API_KEY in Streamlit Secrets.")
    st.stop()


@st.cache_data(ttl=3600, show_spinner=False)
def api_get(endpoint, params=None):
    params = params or {}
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


def image_url(path, size="w500"):
    if path:
        return IMAGE_URL + size + path
    return None


# -------------------- HERO LISTS -------------------------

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

# Known TMDB person IDs for actors that can be difficult to find.
KNOWN_PERSON_IDS = {
    "Naga Chaitanya": 237052,
    "Nagarjuna": 149958,
    "Balakrishna": 150529
}

HERO_ALIASES = {
    "Jr NTR": ["N. T. Rama Rao Jr.", "Jr. NTR", "NTR"],
    "Naga Chaitanya": ["Naga Chaitanya Akkineni"],
    "Nagarjuna": ["Akkineni Nagarjuna", "Nagarjuna Akkineni"],
    "Balakrishna": ["Nandamuri Balakrishna", "NBK"],
    "Venkatesh": ["Venkatesh Daggubati"],
    "Kalyan Ram": ["Nandamuri Kalyan Ram"],
    "Sai Dharam Tej": ["Sai Durgha Tej"],
    "Vaisshnav Tej": ["Panja Vaisshnav Tej"],
    "Bellamkonda Sreenivas": ["Bellamkonda Sai Sreenivas"]
}

# Exclude known titles that should not appear as Prabhas lead-hero films.
EXCLUDED_MOVIES_BY_HERO = {
    "Prabhas": {"mirai", "kannappa"}
}


# -------------------- PERSON SEARCH ----------------------

@st.cache_data(ttl=3600, show_spinner=False)
def search_person(hero_name):
    if hero_name in KNOWN_PERSON_IDS:
        person_id = KNOWN_PERSON_IDS[hero_name]
        data = api_get(f"/person/{person_id}")
        if data.get("id"):
            return data

    names_to_try = [hero_name] + HERO_ALIASES.get(hero_name, [])

    for name in names_to_try:
        data = api_get(
            "/search/person",
            {"query": name, "include_adult": "false"}
        )

        results = data.get("results", [])
        if results:
            return results[0]

    return {}


# -------------------- MOVIE FILTER ----------------------

def is_main_hero_credit(movie, hero_name):
    title = (
        movie.get("title")
        or movie.get("original_title")
        or ""
    ).strip().lower()

    excluded = EXCLUDED_MOVIES_BY_HERO.get(hero_name, set())

    if title in excluded:
        return False

    character = (movie.get("character") or "").lower()

    unwanted_roles = [
        "cameo",
        "guest appearance",
        "special appearance",
        "voice of"
    ]

    if any(role in character for role in unwanted_roles):
        return False

    # TMDB billing order is only a rough guide, not a guaranteed lead-role label.
    order = movie.get("order")

    if order is not None and order > 2:
        return False

    return True


@st.cache_data(ttl=3600, show_spinner=False)
def get_hero_movies(hero_name, language):
    person = search_person(hero_name)

    if not person.get("id"):
        return [], {}

    credits = api_get(
        f"/person/{person['id']}/movie_credits"
    )

    movies = credits.get("cast", [])
    language_code = "te" if language == "Telugu" else "hi"

    filtered = []

    for movie in movies:
        if movie.get("original_language") != language_code:
            continue

        if movie.get("video"):
            continue

        if not movie.get("title"):
            continue

        if not is_main_hero_credit(movie, hero_name):
            continue

        filtered.append(movie)

    # Remove duplicate movie IDs.
    unique = {}
    for movie in filtered:
        unique[movie.get("id")] = movie

    filtered = list(unique.values())

    filtered.sort(
        key=lambda x: x.get("release_date") or "0000-00-00",
        reverse=True
    )

    return filtered, person


# -------------------- MOVIE DETAILS ----------------------

@st.cache_data(ttl=3600, show_spinner=False)
def get_movie_details(movie_id):
    return api_get(
        f"/movie/{movie_id}",
        {"append_to_response": "credits"}
    )


def names_from_crew(crew, jobs):
    return [
        person.get("name")
        for person in crew
        if person.get("job") in jobs
    ]


def show_movie_details(movie_id):
    details = get_movie_details(movie_id)

    if not details or not details.get("id"):
        st.error("Movie details could not be loaded. Please try again.")
        return

    st.markdown("---")
    st.markdown("## 🎬 SELECTED MOVIE DETAILS")

    poster = image_url(details.get("poster_path"), "w500")
    backdrop = image_url(details.get("backdrop_path"), "w1280")

    if backdrop:
        st.image(backdrop, use_container_width=True)

    left, right = st.columns([1, 2])

    with left:
        if poster:
            st.image(poster, use_container_width=True)
        else:
            st.info("Poster not available")

    with right:
        st.markdown(f"### {details.get('title', 'Unknown title')}")

        release = details.get("release_date") or "Not available"
        runtime = details.get("runtime")

        st.write(f"**Release date:** {release}")
        st.write(
            f"**Runtime:** {runtime} minutes"
            if runtime else "**Runtime:** Not available"
        )
        st.write(f"**Rating:** ⭐ {details.get('vote_average', 'N/A')}/10")
        st.write(f"**Votes:** {details.get('vote_count', 'N/A')}")
        st.write(f"**Status:** {details.get('status', 'Not available')}")
        st.write(f"**Original title:** {details.get('original_title', 'N/A')}")

        genres = details.get("genres", [])
        genre_names = ", ".join(g["name"] for g in genres)
        st.write(f"**Genres:** {genre_names or 'Not available'}")

        countries = details.get("production_countries", [])
        country_names = ", ".join(c["name"] for c in countries)
        st.write(f"**Countries:** {country_names or 'Not available'}")

        languages = details.get("spoken_languages", [])
        language_names = ", ".join(
            lang.get("english_name", lang.get("name", ""))
            for lang in languages
        )
        st.write(f"**Languages:** {language_names or 'Not available'}")

    st.markdown("### 📖 Movie Story")
    st.write(details.get("overview") or "Story information not available.")

    st.markdown("### 🎥 Cast and Crew")

    credits = details.get("credits", {})
    cast = credits.get("cast", [])
    crew = credits.get("crew", [])

    directors = names_from_crew(crew, ["Director"])
    writers = names_from_crew(
        crew,
        ["Writer", "Screenplay", "Story"]
    )
    producers = names_from_crew(crew, ["Producer"])
    music = names_from_crew(
        crew,
        ["Original Music Composer", "Music"]
    )

    c1, c2 = st.columns(2)

    with c1:
        st.write("**Director:** " + (", ".join(directors) or "Not available"))
        st.write("**Writers:** " + (", ".join(writers) or "Not available"))

    with c2:
        st.write("**Producers:** " + (", ".join(producers) or "Not available"))
        st.write("**Music:** " + (", ".join(music) or "Not available"))

    st.markdown("### ⭐ Actors and Characters")

    if cast:
        for actor in cast[:15]:
            character = actor.get("character") or "Character not listed"
            st.write(f"• **{actor.get('name', 'Unknown')}** — {character}")
    else:
        st.write("Cast information not available.")

    st.markdown("### 💰 Box Office")

    b1, b2 = st.columns(2)

    with b1:
        budget = details.get("budget", 0)
        st.metric(
            "Budget",
            f"${budget:,}" if budget else "Not available"
        )

    with b2:
        revenue = details.get("revenue", 0)
        st.metric(
            "Revenue",
            f"${revenue:,}" if revenue else "Not available"
        )


# -------------------- MOVIE DISPLAY ----------------------

def show_movies(movies, section_key):
    if not movies:
        st.warning("No matching movies found.")
        return

    st.write(f"**{len(movies)} movies found**")

    for start in range(0, len(movies), 3):
        cols = st.columns(3)

        for col, movie in zip(cols, movies[start:start + 3]):
            with col:
                poster = image_url(movie.get("poster_path"))

                if poster:
                    st.image(poster, use_container_width=True)
                else:
                    st.info("Poster not available")

                title = movie.get("title", "Unknown movie")
                year = (movie.get("release_date") or "")[:4]
                st.markdown(f"**{title}**")
                st.caption(year if year else "Year not available")

                rating = movie.get("vote_average")
                if rating:
                    st.caption(f"⭐ {rating}/10")

                if st.button(
                    "VIEW DETAILS",
                    key=f"{section_key}_{movie.get('id')}",
                    use_container_width=True
                ):
                    st.session_state.selected_movie_id = movie.get("id")
                    st.rerun()


# -------------------- CATEGORY PAGE ---------------------

CATEGORY_GENRES = {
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


@st.cache_data(ttl=1800, show_spinner=False)
def get_category_movies(language, genre_id):
    language_code = "te" if language == "Telugu" else "hi"

    data = api_get(
        "/discover/movie",
        {
            "with_original_language": language_code,
            "with_genres": genre_id,
            "sort_by": "popularity.desc",
            "include_adult": "false",
            "page": 1
        }
    )

    return data.get("results", [])


def categories_page(language):
    st.markdown("## 🎭 MOVIE CATEGORIES")
    st.write(f"Explore {language} movies by category.")

    category = st.selectbox(
        "SELECT MOVIE CATEGORY",
        list(CATEGORY_GENRES.keys()),
        key="category_choice"
    )

    if st.button("SHOW MOVIES", use_container_width=True):
        st.session_state.selected_movie_id = None
        st.session_state.category_loaded = True

    if st.session_state.get("category_loaded", False):
        with st.spinner("Loading category movies..."):
            movies = get_category_movies(
                language,
                CATEGORY_GENRES[category]
            )

        st.markdown(f"### {category} Movies")
        show_movies(movies, "category")

        selected_id = st.session_state.get("selected_movie_id")
        if selected_id:
            show_movie_details(selected_id)


# -------------------- SEARCH PAGE ------------------------

@st.cache_data(ttl=1800, show_spinner=False)
def search_movies(query, language):
    language_code = "te" if language == "Telugu" else "hi"

    data = api_get(
        "/search/movie",
        {
            "query": query,
            "include_adult": "false",
            "page": 1
        }
    )

    results = data.get("results", [])

    return [
        movie for movie in results
        if movie.get("original_language") == language_code
    ]


def search_page(language):
    st.markdown("## 🔍 SEARCH MOVIES")

    query = st.text_input(
        "Enter movie name",
        placeholder="Search your favourite movie..."
    )

    if st.button("SEARCH", use_container_width=True):
        st.session_state.search_results = []
        st.session_state.selected_movie_id = None

        if query.strip():
            with st.spinner("Searching movies..."):
                st.session_state.search_results = search_movies(
                    query.strip(),
                    language
                )
        else:
            st.warning("Please enter a movie name.")

    movies = st.session_state.get("search_results", [])

    if movies:
        show_movies(movies, "search")

    selected_id = st.session_state.get("selected_movie_id")
    if selected_id:
        show_movie_details(selected_id)


# -------------------- HEROES PAGE -------------------------

def heroes_page(language):
    st.markdown("## 🌟 HEROES")

    heroes = TELUGU_HEROES if language == "Telugu" else HINDI_HEROES

    hero = st.selectbox(
        f"SELECT {language.upper()} HERO",
        heroes,
        key=f"hero_{language}"
    )

    if st.button("VIEW HERO MOVIES", use_container_width=True):
        st.session_state.selected_movie_id = None

        with st.spinner(f"Finding movies of {hero}..."):
            movies, person = get_hero_movies(hero, language)

        st.session_state.hero_movies = movies
        st.session_state.hero_person = person
        st.session_state.hero_loaded = hero

    if st.session_state.get("hero_loaded") == hero:
        person = st.session_state.get("hero_person", {})
        movies = st.session_state.get("hero_movies", [])

        if person:
            profile = image_url(person.get("profile_path"), "w500")

            p1, p2 = st.columns([1, 3])

            with p1:
                if profile:
                    st.image(profile, use_container_width=True)

            with p2:
                st.markdown(f"### {hero}")
                st.write(
                    f"**Known for:** {person.get('known_for_department', 'Not available')}"
                )
                st.write(
                    f"**Birthday:** {person.get('birthday') or 'Not available'}"
                )
                st.write(
                    f"**Place of birth:** {person.get('place_of_birth') or 'Not available'}"
                )
                st.write(
                    person.get("biography") or "Biography not available."
                )

        st.markdown(f"### 🎬 {hero} Movies")
        show_movies(movies, "hero")

        st.caption(
            "Filmography is based on TMDB cast billing information. "
            "The API does not provide a guaranteed main-hero classification, "
            "so some titles may be missing or need correction."
        )

        selected_id = st.session_state.get("selected_movie_id")
        if selected_id:
            show_movie_details(selected_id)


# -------------------- HOME PAGE ---------------------------

def home_page(language):
    st.markdown(
        """
        <div class="hero-banner">
            <div class="gold-small">WELCOME TO</div>
            <h1>LANKE PRADEEP MOVIES</h1>
            <p>YOUR CINEMATIC WORLD STARTS HERE</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("## 🎬 Discover Movies")
    st.write(
        f"Explore the world of {language} cinema, discover movies, "
        "and view complete movie information."
    )

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🔍 Search")
        st.write("Find movies by their names.")

    with col2:
        st.markdown("### 🎭 Categories")
        st.write("Explore movies by genre.")

    st.markdown("---")
    st.markdown("### ✨ Explore LANKE PRADEEP MOVIES")
    st.write("Choose Search, Heroes or Categories from the navigation above.")


# -------------------- SESSION STATE -----------------------

if "selected_movie_id" not in st.session_state:
    st.session_state.selected_movie_id = None

if "category_loaded" not in st.session_state:
    st.session_state.category_loaded = False

if "search_results" not in st.session_state:
    st.session_state.search_results = []

if "hero_loaded" not in st.session_state:
    st.session_state.hero_loaded = None

if "hero_movies" not in st.session_state:
    st.session_state.hero_movies = []

if "hero_person" not in st.session_state:
    st.session_state.hero_person = {}


# -------------------- LUXURY GOLD DESIGN ------------------

st.markdown(
    """
    <style>
    .stApp {
        background:
            radial-gradient(circle at top, #29200d 0%, #100f0c 38%, #080808 100%);
        color: #f5f0df;
    }

    section[data-testid="stSidebar"] {
        background: #100e09;
        border-right: 1px solid #9b792d;
    }

    h1, h2, h3, h4 {
        color: #e8c66a !important;
    }

    p, label, span, div {
        color: #eee6d2;
    }

    .hero-banner {
        text-align: center;
        padding: 35px 12px;
        border: 1px solid #b99442;
        border-radius: 18px;
        background: linear-gradient(135deg, #201909, #080808, #30230c);
        margin-bottom: 28px;
        box-shadow: 0 0 25px rgba(207, 165, 65, 0.13);
    }

    .hero-banner h1 {
        color: #f2cf70 !important;
        font-size: clamp(27px, 6vw, 52px);
        font-weight: 900;
        letter-spacing: 2px;
        margin: 10px 0;
    }

    .hero-banner p {
        color: #d4b65e;
        letter-spacing: 3px;
        font-size: 12px;
    }

    .gold-small {
        color: #d8b85c;
        letter-spacing: 4px;
        font-size: 12px;
    }

    div.stButton > button {
        background: linear-gradient(135deg, #e6c56c, #a77b25);
        color: #120e06 !important;
        border: 1px solid #f3d989;
        border-radius: 9px;
        font-weight: 800;
        min-height: 42px;
    }

    div.stButton > button:hover {
        background: #f7dfa0;
        color: #080808 !important;
        border: 1px solid #fff0bd;
    }

    div[data-baseweb="select"] > div {
        background-color: #211b10;
        border: 1px solid #ad8738;
        color: white;
    }

    div[data-baseweb="input"] > div {
        background-color: #211b10;
        border: 1px solid #ad8738;
    }

    img {
        border-radius: 10px;
    }

    hr {
        border-color: #806326;
    }

    [data-testid="stMetric"] {
        background: #19150d;
        border: 1px solid #8d6b2c;
        border-radius: 10px;
        padding: 12px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# -------------------- MAIN NAVIGATION ---------------------

st.markdown(
    """
    <div style="text-align:center; padding:10px;">
        <h2 style="letter-spacing:3px;">🎬 LANKE PRADEEP MOVIES</h2>
        <p style="color:#c9a64f;">TELUGU CINEMA | HINDI CINEMA</p>
    </div>
    """,
    unsafe_allow_html=True
)

language = st.radio(
    "SELECT CINEMA",
    ["Telugu", "Hindi"],
    horizontal=True,
    key="selected_language"
)

st.markdown("---")

page = st.radio(
    "NAVIGATION",
    ["Home", "Search", "Heroes", "Categories"],
    horizontal=True,
    key="main_navigation"
)

st.markdown("---")

if page == "Home":
    home_page(language)

elif page == "Search":
    search_page(language)

elif page == "Heroes":
    heroes_page(language)

elif page == "Categories":
    categories_page(language)


# -------------------- FOOTER ------------------------------

st.markdown("---")
st.markdown(
    """
    <div style="text-align:center; padding:15px;">
        <p style="color:#d8b85c; font-weight:bold;">
            LANKE PRADEEP MOVIES
        </p>
        <p style="font-size:12px; color:#aaa;">
            Created by LANKE PRADEEP| AI & ML Project
        </p>
    </div>
    """,
    unsafe_allow_html=True
)
