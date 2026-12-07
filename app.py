
import streamlit as st
import requests
import os
import html

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="LANKE PRADEEP MOVIES",
    page_icon="🎬",
    layout="wide"
)

# =====================================================
# TMDB API
# =====================================================

try:
    API_KEY = st.secrets["TMDB_API_KEY"]
except Exception:
    API_KEY = os.getenv("TMDB_API_KEY", "")

BASE_URL = "https://api.themoviedb.org/3"
IMAGE_URL = "https://image.tmdb.org/t/p/"

# =====================================================
# ALL TELUGU HEROES - 30
# =====================================================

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

# =====================================================
# ALL HINDI HEROES - 14
# =====================================================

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

# =====================================================
# HERO ALIASES
# =====================================================

HERO_ALIASES = {
    "Jr NTR": [
        "N. T. Rama Rao Jr.",
        "NTR",
        "Jr. NTR",
        "N T Rama Rao Jr"
    ],
    "Naga Chaitanya": [
        "Naga Chaitanya Akkineni"
    ],
    "Nagarjuna": [
        "Akkineni Nagarjuna",
        "Nagarjuna Akkineni"
    ],
    "Balakrishna": [
        "Nandamuri Balakrishna",
        "NBK"
    ],
    "Venkatesh": [
        "Venkatesh Daggubati"
    ],
    "Kalyan Ram": [
        "Nandamuri Kalyan Ram"
    ],
    "Sai Dharam Tej": [
        "Sai Durgha Tej"
    ],
    "Vaisshnav Tej": [
        "Panja Vaisshnav Tej"
    ],
    "Bellamkonda Sreenivas": [
        "Bellamkonda Sai Sreenivas"
    ]
}

KNOWN_HERO_IDS = {
    "Naga Chaitanya": 237052,
    "Nagarjuna": 149958,
    "Balakrishna": 150529
}

# =====================================================
# SESSION STATE
# =====================================================

defaults = {
    "selected_movie": None,
    "selected_language": "Telugu",
    "selected_hero": None,
    "selected_category": None
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# =====================================================
# CINEMATIC LUXURY DESIGN
# =====================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;500;600;700;800&family=Poppins:wght@300;400;500;600;700&display=swap');

html, body, [data-testid="stAppViewContainer"] {
    background:
        radial-gradient(circle at top left, #252019 0%, transparent 35%),
        radial-gradient(circle at bottom right, #17130c 0%, transparent 40%),
        #080808 !important;
    color: #f5e8c8;
    font-family: 'Poppins', sans-serif;
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stMain"] {
    background: transparent;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
    max-width: 1200px;
}

.luxury-header {
    text-align: center;
    padding: 35px 12px 30px 12px;
    border: 1px solid #80652f;
    border-radius: 16px;
    background: linear-gradient(135deg, #17130d, #090909, #21190d);
    box-shadow: 0 0 25px rgba(194, 153, 67, 0.12);
    margin-bottom: 25px;
}

.luxury-header h1 {
    font-family: 'Cinzel', serif;
    color: #e8c77b;
    font-size: clamp(27px, 5vw, 48px);
    font-weight: 800;
    letter-spacing: 3px;
    margin: 15px 0;
}

.luxury-header p {
    color: #d6c29a;
    letter-spacing: 4px;
    font-size: 12px;
}

.gold-line {
    height: 2px;
    width: 100px;
    background: linear-gradient(90deg, transparent, #d7ad55, transparent);
    margin: 15px auto;
}

.welcome-title {
    text-align: center;
    color: #e8c77b;
    font-family: 'Cinzel', serif;
    font-size: clamp(22px, 4vw, 34px);
    letter-spacing: 2px;
    margin: 30px 0;
}

.section-title {
    color: #e8c77b;
    font-family: 'Cinzel', serif;
    font-size: 24px;
    text-align: center;
    margin: 25px 0;
}

.movie-card {
    background: linear-gradient(145deg, #1c1913, #0d0d0d);
    border: 1px solid #80652f;
    border-radius: 12px;
    padding: 18px;
    margin: 12px 0;
}

.movie-title {
    color: #f2d58d;
    font-size: 17px;
    font-weight: 600;
}

.movie-info {
    color: #b9aa8b;
    font-size: 13px;
    margin-top: 7px;
}

div.stButton > button {
    background: linear-gradient(135deg, #d9b45f, #9c742c);
    color: #100d08;
    border: 1px solid #e8c77b;
    border-radius: 8px;
    font-weight: 700;
    letter-spacing: 1px;
    min-height: 42px;
    transition: 0.25s;
}

div.stButton > button:hover {
    background: #f0d28b;
    color: #080808;
    border-color: #fff0bd;
    transform: translateY(-1px);
}

.stSelectbox label,
.stRadio label {
    color: #e8c77b !important;
}

[data-testid="stExpander"] {
    border: 1px solid #80652f;
    border-radius: 10px;
    background: #11100d;
}

.luxury-footer {
    text-align: center;
    padding: 30px 10px;
    margin-top: 45px;
    border-top: 1px solid #80652f;
    color: #bca979;
}

.luxury-footer p {
    font-size: 12px;
    letter-spacing: 1px;
}

div[data-testid="stRadio"] > div {
    justify-content: center;
    gap: 12px;
}

div[data-testid="stRadio"] label {
    background: #17130d;
    border: 1px solid #80652f;
    padding: 8px 18px;
    border-radius: 8px;
}

@media(max-width: 600px) {
    .luxury-header {
        padding: 25px 8px;
    }

    .luxury-header p {
        letter-spacing: 2px;
    }

    .block-container {
        padding-left: 12px;
        padding-right: 12px;
    }
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# TMDB REQUEST
# =====================================================

@st.cache_data(ttl=3600, show_spinner=False)
def tmdb_get(endpoint, params=None):

    if not API_KEY:
        return {}

    request_params = {
        "api_key": API_KEY,
        "language": "en-US"
    }

    if params:
        request_params.update(params)

    try:
        response = requests.get(
            BASE_URL + endpoint,
            params=request_params,
            timeout=20
        )

        if response.status_code == 200:
            return response.json()

        return {}

    except requests.RequestException:
        return {}

# =====================================================
# FIND HERO PERSON ID
# =====================================================

@st.cache_data(ttl=86400, show_spinner=False)
def find_hero(hero_name):

    if hero_name in KNOWN_HERO_IDS:
        return KNOWN_HERO_IDS[hero_name]

    search_names = [hero_name]
    search_names.extend(HERO_ALIASES.get(hero_name, []))

    for name in search_names:

        data = tmdb_get(
            "/search/person",
            {
                "query": name,
                "include_adult": False
            }
        )

        results = data.get("results", [])

        if not results:
            continue

        # Prefer an exact matching person name
        normalized_query = name.lower().replace(".", "").strip()

        for person in results:

            person_name = (
                person.get("name", "")
                .lower()
                .replace(".", "")
                .strip()
            )

            if person_name == normalized_query:
                return person.get("id")

        # Use first search result if no exact match
        return results[0].get("id")

    return None

# =====================================================
# GET ONLY MAIN HERO MOVIES
# =====================================================

@st.cache_data(ttl=3600, show_spinner=False)
def get_hero_movies(hero_name, language):

    person_id = find_hero(hero_name)

    if not person_id:
        return []

    credits = tmdb_get(
        f"/person/{person_id}/movie_credits"
    )

    cast_movies = credits.get("cast", [])

    language_code = "te" if language == "Telugu" else "hi"

    filtered_movies = []
    seen_ids = set()

    for movie in cast_movies:

        movie_id = movie.get("id")

        if not movie_id or movie_id in seen_ids:
            continue

        # Telugu or Hindi only
        if movie.get("original_language") != language_code:
            continue

        # Must have a release date
        if not movie.get("release_date"):
            continue

        # Main lead billing positions only
        try:
            cast_order = int(movie.get("order", 999))
        except (ValueError, TypeError):
            cast_order = 999

        # TMDB order starts from zero
        # 0, 1 and 2 are the first three cast positions
        if cast_order > 2:
            continue

        # Exclude explicitly identified cameo roles
        character = (
            movie.get("character") or ""
        ).lower()

        excluded_roles = [
            "cameo",
            "guest appearance",
            "special appearance",
            "special cameo",
            "as himself",
            "as herself"
        ]

        if any(role in character for role in excluded_roles):
            continue

        seen_ids.add(movie_id)
        filtered_movies.append(movie)

    filtered_movies.sort(
        key=lambda x: x.get("release_date", ""),
        reverse=True
    )

    return filtered_movies

# =====================================================
# MOVIE CATEGORIES
# =====================================================

CATEGORY_IDS = {
    "Action": 28,
    "Comedy": 35,
    "Drama": 18,
    "Romance": 10749,
    "Thriller": 53,
    "Horror": 27,
    "Adventure": 12,
    "Fantasy": 14,
    "Science Fiction": 878,
    "Family": 10751
}

@st.cache_data(ttl=3600, show_spinner=False)
def get_category_movies(category, language):

    language_code = "te" if language == "Telugu" else "hi"

    category_id = CATEGORY_IDS[category]

    data = tmdb_get(
        "/discover/movie",
        {
            "with_genres": category_id,
            "with_original_language": language_code,
            "sort_by": "popularity.desc",
            "include_adult": False,
            "page": 1
        }
    )

    return data.get("results", [])

# =====================================================
# MOVIE DETAILS
# =====================================================

def show_movie_details(movie_id):

    details = tmdb_get(
        f"/movie/{movie_id}",
        {"append_to_response": "credits"}
    )

    if not details:
        st.warning("Movie details could not be loaded.")
        return

    title = details.get("title", "Unknown")
    overview = details.get("overview") or "Overview not available."

    poster = details.get("poster_path")
    backdrop = details.get("backdrop_path")

    release_date = details.get("release_date") or "Unknown"
    year = release_date[:4] if release_date != "Unknown" else "Unknown"

    rating = details.get("vote_average")
    rating_text = (
        f"{rating:.1f}/10"
        if isinstance(rating, (int, float))
        else "Not available"
    )

    runtime = details.get("runtime")
    runtime_text = f"{runtime} minutes" if runtime else "Not available"

    status = details.get("status") or "Not available"
    original_title = details.get("original_title") or title

    genres = details.get("genres", [])
    genre_text = ", ".join(
        genre.get("name", "") for genre in genres
    ) or "Not available"

    countries = details.get("production_countries", [])
    country_text = ", ".join(
        country.get("name", "") for country in countries
    ) or "Not available"

    budget = details.get("budget", 0)
    revenue = details.get("revenue", 0)

    st.markdown("---")

    st.markdown(
        f"<h2 class='section-title'>{html.escape(title)}</h2>",
        unsafe_allow_html=True
    )

    if backdrop:
        st.image(
            IMAGE_URL + "w1280" + backdrop,
            use_container_width=True
        )

    col1, col2 = st.columns([1, 2])

    with col1:

        if poster:
            st.image(
                IMAGE_URL + "w500" + poster,
                use_container_width=True
            )
        else:
            st.info("Poster not available.")

    with col2:

        st.markdown(f"### {title}")

        st.write("**Release year:**", year)
        st.write("**Rating:** ⭐", rating_text)
        st.write("**Release date:**", release_date)
        st.write("**Runtime:**", runtime_text)
        st.write("**Status:**", status)
        st.write("**Original title:**", original_title)
        st.write("**Genres:**", genre_text)
        st.write("**Country:**", country_text)

        st.write(
            "**Budget:**",
            f"${budget:,.0f}" if budget else "Not available"
        )

        st.write(
            "**Revenue:**",
            f"${revenue:,.0f}" if revenue else "Not available"
        )

    st.markdown("### STORY")
    st.write(overview)

    credits = details.get("credits", {})
    cast = credits.get("cast", [])

    if cast:

        st.markdown("### CAST")

        cast_names = [
            person.get("name", "")
            for person in cast[:12]
            if person.get("name")
        ]

        st.write(" • ".join(cast_names))

    crew = credits.get("crew", [])

    directors = [
        person.get("name", "")
        for person in crew
        if person.get("job") == "Director"
    ]

    if directors:
        st.markdown("### DIRECTOR")
        st.write(", ".join(directors))

    st.markdown("---")

# =====================================================
# DISPLAY MOVIES
# =====================================================

def show_movies(movies, key_prefix):

    if not movies:
        st.warning(
            "No matching main-hero movies found in TMDB. "
            "Try another hero or language."
        )
        return

    st.markdown(
        f"<p style='text-align:center;color:#c9ad70;'>"
        f"{len(movies)} MAIN HERO MOVIES FOUND</p>",
        unsafe_allow_html=True
    )

    for index, movie in enumerate(movies):

        movie_id = movie.get("id")

        if not movie_id:
            continue

        title = movie.get("title") or "Unknown movie"

        release_date = movie.get("release_date") or ""
        year = release_date[:4] if release_date else "Year unavailable"

        rating = movie.get("vote_average")

        rating_text = (
            f"{rating:.1f}/10"
            if isinstance(rating, (int, float))
            else "Not rated"
        )

        st.markdown(
            f"""
            <div class="movie-card">
                <div class="movie-title">{html.escape(title)}</div>
                <div class="movie-info">
                    YEAR: {html.escape(year)}
                    &nbsp; | &nbsp;
                    RATING: ⭐ {html.escape(rating_text)}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        button_key = f"{key_prefix}_{movie_id}_{index}"

        if st.button(
            "VIEW DETAILS",
            key=button_key,
            use_container_width=True
        ):

            if st.session_state.selected_movie == movie_id:
                st.session_state.selected_movie = None
            else:
                st.session_state.selected_movie = movie_id

            st.rerun()

        # Show details only for selected movie
        if st.session_state.selected_movie == movie_id:
            show_movie_details(movie_id)

# =====================================================
# CINEMATIC HEADER
# =====================================================

st.html("""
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
""")

# =====================================================
# LANGUAGE SELECTION
# =====================================================

language = st.radio(
    "SELECT CINEMA LANGUAGE",
    ["Telugu", "Hindi"],
    horizontal=True,
    key="language_choice"
)

if language != st.session_state.selected_language:

    st.session_state.selected_language = language
    st.session_state.selected_movie = None
    st.session_state.selected_hero = None
    st.session_state.selected_category = None

    st.rerun()

# =====================================================
# NAVIGATION
# =====================================================

navigation = st.radio(
    "NAVIGATION",
    ["🏠 HOME", "🎭 HEROES", "🎬 CATEGORIES"],
    horizontal=True,
    key="main_navigation"
)

# =====================================================
# HOME
# =====================================================

if navigation == "🏠 HOME":

    st.markdown(
        "<h2 class='welcome-title'>✦ WELCOME TO YOUR CINEMA ✦</h2>",
        unsafe_allow_html=True
    )

# =====================================================
# HEROES
# =====================================================

elif navigation == "🎭 HEROES":

    st.markdown(
        "<h2 class='section-title'>✦ EXPLORE YOUR FAVOURITE HEROES ✦</h2>",
        unsafe_allow_html=True
    )

    heroes = (
        TELUGU_HEROES
        if language == "Telugu"
        else HINDI_HEROES
    )

    selected_hero = st.selectbox(
        "SELECT YOUR FAVOURITE HERO",
        heroes,
        key=f"hero_select_{language}"
    )

    if st.button(
        "EXPLORE HERO MOVIES",
        use_container_width=True
    ):

        st.session_state.selected_hero = selected_hero
        st.session_state.selected_movie = None

        st.rerun()

    if st.session_state.selected_hero:

        hero = st.session_state.selected_hero

        st.markdown(
            f"<h2 class='section-title'>"
            f"{html.escape(hero.upper())}</h2>",
            unsafe_allow_html=True
        )

        with st.spinner("Finding main hero movies..."):

            movies = get_hero_movies(hero, language)

        show_movies(
            movies,
            f"hero_{language}_{hero}"
        )

# =====================================================
# CATEGORIES
# =====================================================

elif navigation == "🎬 CATEGORIES":

    st.markdown(
        "<h2 class='section-title'>✦ EXPLORE MOVIE CATEGORIES ✦</h2>",
        unsafe_allow_html=True
    )

    categories = list(CATEGORY_IDS.keys())

    selected_category = st.selectbox(
        "SELECT MOVIE CATEGORY",
        categories,
        key=f"category_select_{language}"
    )

    if st.button(
        "EXPLORE CATEGORY",
        use_container_width=True
    ):

        st.session_state.selected_category = selected_category
        st.session_state.selected_movie = None

        st.rerun()

    if st.session_state.selected_category:

        category = st.session_state.selected_category

        st.markdown(
            f"<h2 class='section-title'>"
            f"{html.escape(category.upper())} MOVIES</h2>",
            unsafe_allow_html=True
        )

        with st.spinner("Finding movies..."):

            movies = get_category_movies(category, language)

        show_movies(
            movies,
            f"category_{language}_{category}"
        )

# =====================================================
# FOOTER
# =====================================================

st.html("""
<div class="luxury-footer">
    <div class="gold-line"></div>

    <div style="font-family:Cinzel,serif;color:#e8c77b;font-size:19px;">
        LANKE PRADEEP MOVIES
    </div>

    <p>YOUR CINEMA • YOUR EXPERIENCE</p>

    <p>Created by LANKE PRADEEP | AI & ML Project</p>

    <p>Powered by TMDB</p>
</div>
""")
