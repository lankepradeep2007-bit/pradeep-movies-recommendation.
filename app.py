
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
# HERO LISTS
# =====================================================

TELUGU_HEROES = [
    "Prabhas", "Allu Arjun", "Jr NTR", "Ram Charan",
    "Mahesh Babu", "Pawan Kalyan", "Chiranjeevi", "Nani",
    "Vijay Deverakonda", "Ravi Teja", "Nagarjuna",
    "Venkatesh", "Ram Pothineni", "Naga Chaitanya",
    "Balakrishna", "Sumanth", "Tarun", "Manchu Manoj",
    "Manchu Vishnu", "Gopichand", "Nithiin", "Sharwanand",
    "Nikhil Siddhartha", "Adivi Sesh", "Varun Tej",
    "Sai Dharam Tej", "Vaisshnav Tej",
    "Bellamkonda Sreenivas", "Sudheer Babu", "Kalyan Ram"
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
    "Sai Dharam Tej": ["Sai Durgha Tej"],
    "Vaisshnav Tej": ["Panja Vaisshnav Tej"],
    "Bellamkonda Sreenivas": ["Bellamkonda Sai Sreenivas"]
}

KNOWN_HERO_IDS = {
    "Naga Chaitanya": 237052,
    "Nagarjuna": 149958,
    "Balakrishna": 150529
}

# Add verified villain details here if desired.
# Example: VILLAIN_OVERRIDES[12345] = "Actor Name as Character"
VILLAIN_OVERRIDES = {}

# =====================================================
# SESSION STATE
# =====================================================

defaults = {
    "selected_movie": None,
    "selected_language": "Telugu",
    "selected_hero": None,
    "selected_category": None,
    "active_director": None,
    "active_heroine": None,
    "director_results": [],
    "heroine_results": []
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# =====================================================
# CINEMATIC DESIGN - ORIGINAL BLACK AND GOLD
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

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
    max-width: 1200px;
}

.luxury-header {
    text-align: center;
    padding: 35px 12px 30px;
    border: 1px solid #80652f;
    border-radius: 16px;
    background: linear-gradient(135deg, #17130d, #090909, #21190d);
    box-shadow: 0 0 25px rgba(194,153,67,0.12);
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

.detail-heading {
    color: #e8c77b;
    font-family: 'Cinzel', serif;
    border-bottom: 1px solid #80652f;
    padding-bottom: 8px;
    margin-top: 25px;
}

div.stButton > button {
    background: linear-gradient(135deg, #d9b45f, #9c742c);
    color: #100d08;
    border: 1px solid #e8c77b;
    border-radius: 8px;
    font-weight: 700;
    letter-spacing: 1px;
    min-height: 42px;
}

div.stButton > button:hover {
    background: #f0d28b;
    color: #080808;
    border-color: #fff0bd;
}

.stSelectbox label,
.stRadio label {
    color: #e8c77b !important;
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
# TMDB REQUEST - ENGLISH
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
# ENGLISH MOVIE TITLE
# =====================================================

@st.cache_data(ttl=86400, show_spinner=False)
def get_english_title(movie_id):

    details = tmdb_get(f"/movie/{movie_id}")
    title = details.get("title", "")

    if title:
        return title

    alternatives = tmdb_get(
        f"/movie/{movie_id}/alternative_titles"
    )

    for item in alternatives.get("titles", []):

        if item.get("iso_3166_1") in ["US", "GB", "IN"]:
            if item.get("title"):
                return item["title"]

    return "English title unavailable"

# =====================================================
# FIND HERO
# =====================================================

@st.cache_data(ttl=86400, show_spinner=False)
def find_hero(hero_name):

    if hero_name in KNOWN_HERO_IDS:
        return KNOWN_HERO_IDS[hero_name]

    names = [hero_name]
    names.extend(HERO_ALIASES.get(hero_name, []))

    for name in names:

        data = tmdb_get(
            "/search/person",
            {"query": name, "include_adult": False}
        )

        results = data.get("results", [])

        if not results:
            continue

        query = name.lower().replace(".", "").strip()

        for person in results:

            result_name = (
                person.get("name", "")
                .lower()
                .replace(".", "")
                .strip()
            )

            if result_name == query:
                return person.get("id")

        return results[0].get("id")

    return None

# =====================================================
# MAIN HERO MOVIES
# =====================================================

@st.cache_data(ttl=3600, show_spinner=False)
def get_hero_movies(hero_name, language):

    person_id = find_hero(hero_name)

    if not person_id:
        return []

    credits = tmdb_get(
        f"/person/{person_id}/movie_credits"
    )

    language_code = "te" if language == "Telugu" else "hi"

    filtered = []
    seen = set()

    for movie in credits.get("cast", []):

        movie_id = movie.get("id")

        if not movie_id or movie_id in seen:
            continue

        if movie.get("original_language") != language_code:
            continue

        if not movie.get("release_date"):
            continue

        try:
            cast_order = int(movie.get("order", 999))
        except (ValueError, TypeError):
            cast_order = 999

        if cast_order > 2:
            continue

        character = (movie.get("character") or "").lower()

        excluded = [
            "cameo",
            "guest appearance",
            "special appearance",
            "special cameo",
            "as himself",
            "as herself"
        ]

        if any(role in character for role in excluded):
            continue

        seen.add(movie_id)
        movie["display_title"] = get_english_title(movie_id)
        filtered.append(movie)

    filtered.sort(
        key=lambda x: x.get("release_date", ""),
        reverse=True
    )

    return filtered

# =====================================================
# CATEGORIES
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

    data = tmdb_get(
        "/discover/movie",
        {
            "with_genres": CATEGORY_IDS[category],
            "with_original_language": language_code,
            "sort_by": "popularity.desc",
            "include_adult": False,
            "page": 1
        }
    )

    movies = data.get("results", [])

    for movie in movies:
        movie["display_title"] = get_english_title(movie["id"])

    return movies

# =====================================================
# SEARCH DIRECTORS AND HEROINES
# =====================================================

@st.cache_data(ttl=86400, show_spinner=False)
def search_people(name):

    if not name.strip():
        return []

    data = tmdb_get(
        "/search/person",
        {
            "query": name,
            "include_adult": False
        }
    )

    return data.get("results", [])

# =====================================================
# GET DIRECTOR / HEROINE MOVIES
# =====================================================

@st.cache_data(ttl=3600, show_spinner=False)
def get_person_movies(person_id, language, person_type):

    credits = tmdb_get(
        f"/person/{person_id}/movie_credits"
    )

    language_code = "te" if language == "Telugu" else "hi"

    movies = []

    if person_type == "Director":

        for movie in credits.get("crew", []):

            if movie.get("job") != "Director":
                continue

            if movie.get("original_language") != language_code:
                continue

            if not movie.get("release_date"):
                continue

            movies.append(movie)

    else:

        for movie in credits.get("cast", []):

            if movie.get("original_language") != language_code:
                continue

            if not movie.get("release_date"):
                continue

            # Lead billing positions
            try:
                order = int(movie.get("order", 999))
            except (ValueError, TypeError):
                order = 999

            if order > 2:
                continue

            movies.append(movie)

    unique = {
        movie["id"]: movie
        for movie in movies
        if movie.get("id")
    }

    result = list(unique.values())

    for movie in result:
        movie["display_title"] = get_english_title(movie["id"])

    result.sort(
        key=lambda x: x.get("release_date", ""),
        reverse=True
    )

    return result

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

    title = details.get("title") or "Title unavailable"
    overview = details.get("overview") or "Story information unavailable."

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

    genres = ", ".join(
        g.get("name", "")
        for g in details.get("genres", [])
    ) or "Not available"

    countries = ", ".join(
        c.get("name", "")
        for c in details.get("production_countries", [])
    ) or "Not available"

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
            st.info("Poster unavailable.")

    with col2:

        st.markdown(f"### {title}")
        st.write("**Year:**", year)
        st.write("**Rating:** ⭐", rating_text)
        st.write("**Release date:**", release_date)
        st.write("**Runtime:**", runtime_text)
        st.write("**Genres:**", genres)
        st.write("**Country:**", countries)

    st.markdown(
        "<h3 class='detail-heading'>MOVIE STORY</h3>",
        unsafe_allow_html=True
    )
    st.write(overview)

    credits = details.get("credits", {})
    cast = sorted(
        credits.get("cast", []),
        key=lambda person: person.get("order", 999)
    )
    crew = credits.get("crew", [])

    # DIRECTOR
    directors = [
        p.get("name")
        for p in crew
        if p.get("job") == "Director"
    ]

    st.markdown(
        "<h3 class='detail-heading'>DIRECTOR</h3>",
        unsafe_allow_html=True
    )

    st.write(", ".join(directors) if directors else "Not available")

    # HEROINE / LEAD ACTRESS
    heroines = [
        p for p in cast
        if p.get("gender") == 1
    ]

    st.markdown(
        "<h3 class='detail-heading'>HEROINE / LEAD ACTRESS</h3>",
        unsafe_allow_html=True
    )

    if heroines:

        for person in heroines[:5]:

            name = person.get("name", "Unknown")
            character = person.get("character") or "Character unavailable"

            st.write(f"**{name}** — {character}")

    else:
        st.write("Heroine information not available.")

    # MAIN CAST AND CHARACTERS
    st.markdown(
        "<h3 class='detail-heading'>MAIN CAST & CHARACTERS</h3>",
        unsafe_allow_html=True
    )

    if cast:

        for person in cast[:20]:

            name = person.get("name", "Unknown")
            character = person.get("character") or "Character unavailable"

            st.write(f"**{name}** — {character}")

    else:
        st.write("Cast information not available.")

    # VILLAIN
    st.markdown(
        "<h3 class='detail-heading'>VILLAIN / ANTAGONIST</h3>",
        unsafe_allow_html=True
    )

    villain = VILLAIN_OVERRIDES.get(movie_id)

    if villain:
        st.write(villain)
    else:
        st.info(
            "TMDB does not reliably identify the villain. "
            "Check the supporting cast and character names above."
        )

    # OTHER CREW
    crew_jobs = [
        ("Music Director", ["Original Music Composer", "Music"]),
        ("Writer", ["Writer", "Screenplay", "Story"]),
        ("Producer", ["Producer"]),
        ("Cinematography", ["Director of Photography"])
    ]

    for heading, jobs in crew_jobs:

        names = [
            p.get("name")
            for p in crew
            if p.get("job") in jobs and p.get("name")
        ]

        if names:

            st.markdown(
                f"<h3 class='detail-heading'>{heading.upper()}</h3>",
                unsafe_allow_html=True
            )

            st.write(", ".join(dict.fromkeys(names)))

    st.markdown("---")

# =====================================================
# SHOW MOVIES
# =====================================================

def show_movies(movies, key_prefix):

    if not movies:
        st.warning("No matching movies found in TMDB.")
        return

    st.markdown(
        f"<p style='text-align:center;color:#c9ad70;'>"
        f"{len(movies)} MOVIES FOUND</p>",
        unsafe_allow_html=True
    )

    for index, movie in enumerate(movies):

        movie_id = movie.get("id")

        if not movie_id:
            continue

        title = (
            movie.get("display_title")
            or movie.get("title")
            or "Unknown movie"
        )

        year = (
            movie.get("release_date", "")[:4]
            if movie.get("release_date")
            else "Year unavailable"
        )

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

        if st.button(
            "VIEW DETAILS",
            key=f"{key_prefix}_{movie_id}_{index}",
            use_container_width=True
        ):

            if st.session_state.selected_movie == movie_id:
                st.session_state.selected_movie = None
            else:
                st.session_state.selected_movie = movie_id

            st.rerun()

        if st.session_state.selected_movie == movie_id:
            show_movie_details(movie_id)

# =====================================================
# HEADER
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
# LANGUAGE SELECTOR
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
    st.session_state.active_director = None
    st.session_state.active_heroine = None

    st.rerun()

# =====================================================
# NAVIGATION - FIVE SECTIONS
# =====================================================

navigation = st.radio(
    "NAVIGATION",
    [
        "🏠 HOME",
        "🎭 HEROES",
        "🎬 CATEGORIES",
        "🎥 DIRECTORS",
        "🌟 HEROINES"
    ],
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

    if st.button("EXPLORE HERO MOVIES", use_container_width=True):

        st.session_state.selected_hero = selected_hero
        st.session_state.selected_movie = None

        st.rerun()

    if st.session_state.selected_hero:

        hero = st.session_state.selected_hero

        st.markdown(
            f"<h2 class='section-title'>{html.escape(hero.upper())}</h2>",
            unsafe_allow_html=True
        )

        with st.spinner("Finding main hero movies..."):
            movies = get_hero_movies(hero, language)

        show_movies(movies, f"hero_{language}_{hero}")

# =====================================================
# CATEGORIES
# =====================================================

elif navigation == "🎬 CATEGORIES":

    st.markdown(
        "<h2 class='section-title'>✦ EXPLORE MOVIE CATEGORIES ✦</h2>",
        unsafe_allow_html=True
    )

    selected_category = st.selectbox(
        "SELECT MOVIE CATEGORY",
        list(CATEGORY_IDS.keys()),
        key=f"category_select_{language}"
    )

    if st.button("EXPLORE CATEGORY", use_container_width=True):

        st.session_state.selected_category = selected_category
        st.session_state.selected_movie = None

        st.rerun()

    if st.session_state.selected_category:

        category = st.session_state.selected_category

        st.markdown(
            f"<h2 class='section-title'>{html.escape(category.upper())} MOVIES</h2>",
            unsafe_allow_html=True
        )

        with st.spinner("Finding movies..."):
            movies = get_category_movies(category, language)

        show_movies(movies, f"category_{language}_{category}")

# =====================================================
# DIRECTORS
# =====================================================

elif navigation == "🎥 DIRECTORS":

    st.markdown(
        "<h2 class='section-title'>✦ EXPLORE DIRECTORS ✦</h2>",
        unsafe_allow_html=True
    )

    director_name = st.text_input(
        "SEARCH DIRECTOR NAME",
        placeholder="Enter director name...",
        key="director_search_input"
    )

    if st.button("SEARCH DIRECTOR", use_container_width=True):

        st.session_state.selected_movie = None
        st.session_state.active_director = None

        results = search_people(director_name)

        directors = [
            person for person in results
            if person.get("known_for_department") == "Directing"
        ]

        st.session_state.director_results = directors

    directors = st.session_state.director_results

    if directors:

        selected_director = st.selectbox(
            "SELECT DIRECTOR",
            directors,
            format_func=lambda x: x.get("name", "Unknown"),
            key="director_person_select"
        )

        if st.button(
            "EXPLORE DIRECTOR MOVIES",
            use_container_width=True
        ):

            st.session_state.active_director = selected_director
            st.session_state.selected_movie = None
            st.rerun()

    elif director_name and st.session_state.director_results == []:
        st.caption("Search for a director to see matching results.")

    if st.session_state.active_director:

        director = st.session_state.active_director

        st.markdown(
            f"<h2 class='section-title'>"
            f"{html.escape(director.get('name', '').upper())}</h2>",
            unsafe_allow_html=True
        )

        with st.spinner("Finding director movies..."):

            movies = get_person_movies(
                director["id"],
                language,
                "Director"
            )

        show_movies(
            movies,
            f"director_{director['id']}_{language}"
        )

# =====================================================
# HEROINES
# =====================================================

elif navigation == "🌟 HEROINES":

    st.markdown(
        "<h2 class='section-title'>✦ EXPLORE HEROINES ✦</h2>",
        unsafe_allow_html=True
    )

    heroine_name = st.text_input(
        "SEARCH HEROINE NAME",
        placeholder="Enter heroine name...",
        key="heroine_search_input"
    )

    if st.button("SEARCH HEROINE", use_container_width=True):

        st.session_state.selected_movie = None
        st.session_state.active_heroine = None

        results = search_people(heroine_name)

        heroines = [
            person for person in results
            if person.get("gender") == 1
        ]

        st.session_state.heroine_results = heroines

    heroines = st.session_state.heroine_results

    if heroines:

        selected_heroine = st.selectbox(
            "SELECT HEROINE",
            heroines,
            format_func=lambda x: x.get("name", "Unknown"),
            key="heroine_person_select"
        )

        if st.button(
            "EXPLORE HEROINE MOVIES",
            use_container_width=True
        ):

            st.session_state.active_heroine = selected_heroine
            st.session_state.selected_movie = None
            st.rerun()

    elif heroine_name and st.session_state.heroine_results == []:
        st.caption("Search for a heroine to see matching results.")

    if st.session_state.active_heroine:

        heroine = st.session_state.active_heroine

        st.markdown(
            f"<h2 class='section-title'>"
            f"{html.escape(heroine.get('name', '').upper())}</h2>",
            unsafe_allow_html=True
        )

        with st.spinner("Finding heroine movies..."):

            movies = get_person_movies(
                heroine["id"],
                language,
                "Heroine"
            )

        show_movies(
            movies,
            f"heroine_{heroine['id']}_{language}"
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
