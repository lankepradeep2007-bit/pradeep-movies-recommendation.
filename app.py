
import streamlit as st
import requests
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

# ==========================================
# ALL 44 HEROES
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
# KNOWN TMDB PERSON IDS
# ==========================================

KNOWN_PERSON_IDS = {
    "Naga Chaitanya": 237052,
    "Nagarjuna": 149958,
    "Balakrishna": 150529
}

# ==========================================
# HERO NAME ALIASES
# ==========================================

HERO_ALIASES = {
    "Naga Chaitanya": [
        "Naga Chaitanya",
        "Naga Chaitanya Akkineni"
    ],
    "Nagarjuna": [
        "Nagarjuna",
        "Akkineni Nagarjuna"
    ],
    "Balakrishna": [
        "Balakrishna",
        "Nandamuri Balakrishna"
    ],
    "Jr NTR": [
        "Jr NTR",
        "N. T. Rama Rao Jr.",
        "Nandamuri Taraka Rama Rao"
    ],
    "Ram Pothineni": [
        "Ram Pothineni",
        "Ram"
    ],
    "Ram Charan": [
        "Ram Charan",
        "Ram Charan Teja"
    ],
    "Allu Arjun": [
        "Allu Arjun"
    ],
    "Pawan Kalyan": [
        "Pawan Kalyan",
        "Konidela Pawan Kalyan"
    ],
    "Chiranjeevi": [
        "Chiranjeevi",
        "Konidela Chiranjeevi"
    ],
    "Mahesh Babu": [
        "Mahesh Babu",
        "Ghattamaneni Mahesh Babu"
    ],
    "Venkatesh": [
        "Venkatesh",
        "Daggubati Venkatesh"
    ],
    "Kalyan Ram": [
        "Kalyan Ram",
        "Nandamuri Kalyan Ram"
    ],
    "Sai Dharam Tej": [
        "Sai Dharam Tej",
        "Sai Durgha Tej"
    ],
    "Bellamkonda Sreenivas": [
        "Bellamkonda Sreenivas",
        "Bellamkonda Sai Sreenivas"
    ],
    "Vaisshnav Tej": [
        "Vaisshnav Tej",
        "Panja Vaisshnav Tej"
    ],
    "Nikhil Siddhartha": [
        "Nikhil Siddhartha",
        "Nikhil"
    ],
    "Adivi Sesh": [
        "Adivi Sesh",
        "Adivi Sesh Sunny Chandra"
    ]
}

# ==========================================
# API KEY
# ==========================================

def get_api_key():
    try:
        return st.secrets["TMDB_API_KEY"]
    except Exception:
        st.error(
            "TMDB API key is missing. "
            "Please add TMDB_API_KEY in Streamlit Secrets."
        )
        return None


API_KEY = get_api_key()


# ==========================================
# TMDB API REQUEST
# ==========================================

def api_get(endpoint, params=None):

    if not API_KEY:
        return {}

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

    except requests.exceptions.HTTPError:
        st.error(
            f"TMDB API error: {response.status_code}"
        )
        return {}

    except requests.exceptions.RequestException as error:
        st.error(f"Network error: {error}")
        return {}

    except ValueError:
        st.error("Invalid response from TMDB.")
        return {}


# ==========================================
# NORMALIZE HERO NAME
# ==========================================

def normalize_name(name):

    return "".join(
        character.lower()
        for character in name
        if character.isalnum()
    )


# ==========================================
# SEARCH HERO
# ==========================================

@st.cache_data(ttl=86400, show_spinner=False)
def search_person(hero_name):

    # Known IDs first
    if hero_name in KNOWN_PERSON_IDS:

        person = api_get(
            f"/person/{KNOWN_PERSON_IDS[hero_name]}"
        )

        if person and person.get("id"):
            return person

    aliases = HERO_ALIASES.get(
        hero_name,
        [hero_name]
    )

    candidates = []

    for alias in aliases:

        data = api_get(
            "/search/person",
            {
                "query": alias,
                "include_adult": False,
                "language": "en-US",
                "page": 1
            }
        )

        results = data.get("results", [])

        for person in results:

            if person.get("id") not in [
                item.get("id") for item in candidates
            ]:
                candidates.append(person)

        exact = [
            person for person in results
            if normalize_name(person.get("name", ""))
            == normalize_name(alias)
        ]

        if exact:

            exact.sort(
                key=lambda item: item.get("popularity", 0),
                reverse=True
            )

            return exact[0]

    if not candidates:
        return None

    target = normalize_name(hero_name)

    candidates.sort(
        key=lambda person: (
            normalize_name(person.get("name", "")) == target,
            person.get("popularity", 0)
        ),
        reverse=True
    )

    return candidates[0]


# ==========================================
# GET HERO MOVIES
# ==========================================

@st.cache_data(ttl=86400, show_spinner=False)
def get_hero_movies(hero_name, language):

    person = search_person(hero_name)

    if not person:
        return [], False, None

    person_id = person.get("id")

    credits = api_get(
        f"/person/{person_id}/movie_credits",
        {"language": "en-US"}
    )

    cast = credits.get("cast", [])

    # Exclude voice-only and duplicate movie credits
    cast = [
        movie for movie in cast
        if movie.get("id")
        and movie.get("media_type", "movie") == "movie"
        and movie.get("character", "").lower() != "voice"
    ]

    language_code = LANG_CODES[language]

    # Strict original-language filtering first
    matching_movies = [
        movie for movie in cast
        if movie.get("original_language") == language_code
    ]

    fallback_used = False

    # Fallback if TMDB language metadata is missing
    if not matching_movies and cast:
        matching_movies = cast
        fallback_used = True

    unique_movies = {}

    for movie in matching_movies:
        unique_movies[movie["id"]] = movie

    movies = list(unique_movies.values())

    movies.sort(
        key=lambda movie: (
            movie.get("release_date") or "0000-00-00"
        ),
        reverse=True
    )

    return movies, fallback_used, person


# ==========================================
# MOVIE YEAR
# ==========================================

def get_movie_year(movie):

    release_date = movie.get("release_date", "")

    if release_date and len(release_date) >= 4:
        return release_date[:4]

    return "Year unknown"


# ==========================================
# MONEY FORMAT
# ==========================================

def money_format(amount):

    if not amount:
        return "Not listed in TMDB"

    return f"${amount:,.0f}"


# ==========================================
# MOVIE DETAILS
# ==========================================

@st.cache_data(ttl=86400, show_spinner=False)
def get_movie_details(movie_id):

    return api_get(
        f"/movie/{movie_id}",
        {
            "append_to_response": "credits,release_dates",
            "language": "en-US"
        }
    )


# ==========================================
# DISPLAY MOVIE DETAILS
# ==========================================

def show_movie_details(movie, hero_name):

    details = get_movie_details(movie["id"])

    if not details:
        st.warning("Movie details are not available.")
        return

    st.markdown(
        """
        <div class="movie-detail-panel">
            <h2>🎬 MOVIE DETAILS</h2>
        </div>
        """,
        unsafe_allow_html=True
    )

    poster = details.get("poster_path")

    if poster:
        st.image(
            IMAGE_URL + poster,
            width=250
        )
    else:
        st.info("Poster not available in TMDB.")

    backdrop = details.get("backdrop_path")

    if backdrop:
        st.image(
            BACKDROP_URL + backdrop,
            use_container_width=True
        )

    title = (
        details.get("title")
        or movie.get("title")
        or "Unknown movie"
    )

    st.markdown(f"## {html.escape(title)}")

    release_date = (
        details.get("release_date")
        or movie.get("release_date")
        or "Not listed in TMDB"
    )

    st.write("**Release date:**", release_date)
    st.write("**Year:**", get_movie_year(details))

    runtime = details.get("runtime")

    st.write(
        "**Runtime:**",
        f"{runtime} minutes" if runtime else "Not listed"
    )

    st.write(
        "**Rating:**",
        details.get("vote_average", "Not listed")
    )

    st.write(
        "**Votes:**",
        details.get("vote_count", "Not listed")
    )

    st.write(
        "**Status:**",
        details.get("status") or "Not listed"
    )

    st.write(
        "**Original title:**",
        details.get("original_title") or "Not listed"
    )

    st.write("**Hero:**", hero_name)

    st.write(
        "**Character:**",
        movie.get("character") or "Not listed in TMDB"
    )

    # Story
    st.markdown("### 📖 STORY")

    st.write(
        details.get("overview")
        or "Story information not available."
    )

    # Genres
    genres = [
        item.get("name")
        for item in details.get("genres", [])
    ]

    st.markdown("### 🎭 GENRES")

    st.write(
        ", ".join(genres) if genres else "Not listed"
    )

    # Countries
    countries = [
        item.get("name")
        for item in details.get("production_countries", [])
    ]

    st.markdown("### 🌍 PRODUCTION COUNTRIES")

    st.write(
        ", ".join(countries) if countries else "Not listed"
    )

    # Languages
    languages = [
        item.get("english_name")
        for item in details.get("spoken_languages", [])
    ]

    st.markdown("### 🗣️ LANGUAGES")

    st.write(
        ", ".join(languages) if languages else "Not listed"
    )

    # Production information
    st.markdown("### 💰 PRODUCTION INFORMATION")

    st.write(
        "**Budget:**",
        money_format(details.get("budget"))
    )

    st.write(
        "**Box office:**",
        money_format(details.get("revenue"))
    )

    # Crew
    credits = details.get("credits", {})
    crew = credits.get("crew", [])

    def crew_names(jobs):

        names = []

        for member in crew:

            if member.get("job") in jobs:

                name = member.get("name")

                if name and name not in names:
                    names.append(name)

        return names

    st.markdown("### 🎥 MOVIE CREW")

    st.write(
        "**Director:**",
        ", ".join(crew_names(["Director"])) or "Not listed"
    )

    st.write(
        "**Writers:**",
        ", ".join(
            crew_names(["Writer", "Screenplay", "Story"])
        ) or "Not listed"
    )

    st.write(
        "**Producers:**",
        ", ".join(crew_names(["Producer"])) or "Not listed"
    )

    st.write(
        "**Music:**",
        ", ".join(
            crew_names([
                "Original Music Composer",
                "Music"
            ])
        ) or "Not listed"
    )

    # Cast
    cast = credits.get("cast", [])

    st.markdown("### ⭐ MAIN CAST")

    if cast:

        for member in cast[:20]:

            name = member.get("name", "Unknown")
            character = member.get("character", "Not listed")

            st.write(f"**{name}** — {character}")

    else:
        st.write("Cast information not available.")

    st.caption(
        "Cast roles are displayed as listed by TMDB. "
        "Heroine and villain roles may not be separately identified."
    )


# ==========================================
# CINEMATIC LUXURY DESIGN
# ==========================================

st.markdown(
    """
    <style>

    .stApp {
        background:
            radial-gradient(
                circle at top left,
                #302052 0%,
                #101020 45%,
                #080810 100%
            );
        color: white;
    }

    header[data-testid="stHeader"] {
        background: transparent;
    }

    .block-container {
        max-width: 1050px;
        padding-top: 1.5rem;
    }

    .luxury-header {
        text-align: center;
        padding: 35px 15px;
        border: 2px solid #d7ad55;
        border-radius: 20px;
        background:
            linear-gradient(
                135deg,
                #211638,
                #11101f,
                #39234f
            );
        box-shadow:
            0 0 25px rgba(215,173,85,0.25);
        margin-bottom: 25px;
    }

    .luxury-header h1 {
        color: #f3d17b;
        font-size: clamp(30px, 6vw, 55px);
        font-weight: 900;
        letter-spacing: 2px;
        margin-bottom: 10px;
    }

    .luxury-header p {
        color: #eee0bd;
        font-size: 14px;
        letter-spacing: 3px;
    }

    .cinema-banner {
        text-align: center;
        padding: 17px;
        margin: 20px 0;
        border: 1px solid #d7ad55;
        border-radius: 13px;
        background: linear-gradient(
            110deg,
            #241538,
            #151225
        );
    }

    .cinema-banner h2 {
        color: #f4d17c;
        font-size: 27px;
        font-weight: 900;
        margin: 0;
    }

    .movie-detail-panel {
        padding: 12px;
        margin-top: 10px;
        border: 1px solid #d7ad55;
        border-radius: 12px;
        background: #211832;
    }

    .movie-detail-panel h2 {
        color: #f4d17c;
        text-align: center;
    }

    div.stButton > button {
        width: 100%;
        min-height: 48px;
        border: 1px solid #d7ad55;
        border-radius: 10px;
        color: #f5d78c;
        background: #20172e;
        font-weight: 700;
        text-align: left;
        transition: 0.2s;
    }

    div.stButton > button:hover {
        background: #49305d;
        color: white;
        border: 1px solid #ffe09a;
        box-shadow: 0 0 12px #b58b42;
    }

    div[data-testid="stSelectbox"] label,
    div[data-testid="stRadio"] label {
        color: #f3d17b !important;
    }

    .footer {
        text-align: center;
        color: #c7b58c;
        border-top: 1px solid #8b6c36;
        margin-top: 40px;
        padding: 20px 5px;
        font-size: 13px;
    }

    @media (max-width: 600px) {

        .block-container {
            padding-left: 12px;
            padding-right: 12px;
        }

        .luxury-header {
            padding: 25px 8px;
        }

        .luxury-header h1 {
            font-size: 30px;
            letter-spacing: 1px;
        }

        .luxury-header p {
            font-size: 10px;
            letter-spacing: 1px;
        }

        .cinema-banner h2 {
            font-size: 23px;
        }
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ==========================================
# MAIN HEADER
# ==========================================

st.markdown(
    """
    <div class="luxury-header">
        <h1>LANKE PRADEEP MOVIES</h1>
        <p>YOUR CINEMA. YOUR STARS. YOUR ENTERTAINMENT.</p>
    </div>
    """,
    unsafe_allow_html=True
)


# ==========================================
# LANGUAGE SELECTION
# ==========================================

language = st.radio(
    "SELECT CINEMA LANGUAGE",
    ["Telugu", "Hindi"],
    horizontal=True,
    key="active_language"
)

if language == "Telugu":

    st.markdown(
        """
        <div class="cinema-banner">
            <h2>🎬 TELUGU CINEMA 🎬</h2>
        </div>
        """,
        unsafe_allow_html=True
    )

else:

    st.markdown(
        """
        <div class="cinema-banner">
            <h2>🎬 HINDI CINEMA 🎬</h2>
        </div>
        """,
        unsafe_allow_html=True
    )


# ==========================================
# HERO SELECTION
# ==========================================

hero = st.selectbox(
    "SELECT YOUR FAVOURITE HERO",
    HEROES[language],
    key="selected_hero"
)

if (
    st.session_state.get("previous_hero") != hero
    or st.session_state.get("previous_language") != language
):

    st.session_state["selected_movie_id"] = None
    st.session_state["previous_hero"] = hero
    st.session_state["previous_language"] = language


# ==========================================
# SHOW MOVIES BUTTON
# ==========================================

if st.button(
    "✨ SHOW MOVIES",
    key="show_movies",
    use_container_width=True
):

    st.session_state["load_movies"] = True
    st.session_state["selected_movie_id"] = None


# ==========================================
# DISPLAY MOVIES
# ==========================================

if st.session_state.get("load_movies", False):

    with st.spinner(f"Finding movies of {hero}..."):

        movies, fallback_used, person = get_hero_movies(
            hero,
            language
        )

    if not person:

        st.error(
            f"Could not find {hero} in TMDB. "
            "Please try again later."
        )

    elif not movies:

        st.warning(
            f"No movie credits were returned for {hero}. "
            "TMDB may not have this hero's filmography."
        )

    else:

        st.success(
            f"Found {len(movies)} movie credits for {hero}."
        )

        if fallback_used:

            st.warning(
                "TMDB did not mark any credits with the selected "
                "language. Showing available non-voice movie credits. "
                "Some may not be Telugu or Hindi films."
            )

        st.markdown(
            f"### 🎥 {hero} — Movie Collection"
        )

        for index, movie in enumerate(movies):

            movie_id = movie.get("id")

            title = (
                movie.get("title")
                or movie.get("original_title")
                or "Unknown movie"
            )

            year = get_movie_year(movie)

            selected = (
                st.session_state.get("selected_movie_id")
                == movie_id
            )

            label = (
                f"▼  {title} ({year})"
                if selected
                else f"▶  {title} ({year})"
            )

            if st.button(
                label,
                key=f"movie_{movie_id}_{index}",
                use_container_width=True
            ):

                st.session_state["selected_movie_id"] = movie_id
                st.rerun()

            # Details directly below selected movie
            if selected:
                show_movie_details(movie, hero)


# ==========================================
# FOOTER
# ==========================================

st.markdown(
    """
    <div class="footer">
        LANKE PRADEEP MOVIES<br>
        Created by LANKE PRADEEP| AI & ML Project
    </div>
    """,
    unsafe_allow_html=True
)
