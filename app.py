
import streamlit as st
import requests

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
# CUSTOM DESIGN
# ==========================================

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #080b14, #151525, #080b14);
    color: white;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
    max-width: 1250px;
}

.main-title {
    text-align: center;
    font-size: clamp(17px, 4.5vw, 42px);
    font-weight: 900;
    color: #f5c542;
    letter-spacing: 1px;
    white-space: nowrap;
    margin-bottom: 5px;
}

.sub-title {
    text-align: center;
    color: #dddddd;
    font-size: 17px;
    margin-bottom: 30px;
}

.welcome-title {
    text-align: center;
    font-size: clamp(13px, 4vw, 34px);
    font-weight: 900;
    color: #f5c542;
    white-space: nowrap;
}

.section-title {
    color: #f5c542;
    font-size: 25px;
    font-weight: bold;
    margin-top: 20px;
}

.movie-title {
    color: #f5c542;
    font-size: 20px;
    font-weight: bold;
}

.hero-box {
    background: #191c2c;
    border: 1px solid #34384c;
    border-radius: 15px;
    padding: 22px;
    text-align: center;
    margin-bottom: 20px;
}

.footer {
    text-align: center;
    color: #aaaaaa;
    padding: 25px;
    border-top: 1px solid #333;
    margin-top: 40px;
}

.stButton > button {
    background: linear-gradient(90deg, #d6a629, #f5d36a);
    color: #101010;
    border: none;
    border-radius: 10px;
    font-weight: bold;
    min-height: 42px;
}

.stButton > button:hover {
    background: #ffffff;
    color: #111111;
}

div[data-baseweb="select"] {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# HERO LIST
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


LANGUAGE_CODES = {
    "Telugu": "te",
    "Hindi": "hi"
}


# ==========================================
# TMDB API
# ==========================================

BASE_URL = "https://api.themoviedb.org/3"
IMAGE_URL = "https://image.tmdb.org/t/p/w500"


def get_api_key():
    try:
        return st.secrets["TMDB_API_KEY"]
    except Exception:
        return None


def api_get(endpoint, params=None):

    api_key = get_api_key()

    if not api_key:
        return None

    if params is None:
        params = {}

    params = params.copy()
    params["api_key"] = api_key

    try:
        response = requests.get(
            BASE_URL + endpoint,
            params=params,
            timeout=20
        )

        response.raise_for_status()
        return response.json()

    except requests.RequestException:
        return None


# ==========================================
# SEARCH ACTOR
# ==========================================

@st.cache_data(ttl=86400)
def search_person(hero_name):

    data = api_get(
        "/search/person",
        {
            "query": hero_name,
            "include_adult": False
        }
    )

    if not data or not data.get("results"):
        return None

    results = data["results"]

    exact_matches = [
        person for person in results
        if person.get("name", "").lower() == hero_name.lower()
    ]

    if exact_matches:
        return exact_matches[0]["id"]

    return results[0]["id"]


# ==========================================
# GET HERO MOVIES
# ==========================================

@st.cache_data(ttl=86400)
def get_hero_movies(hero_name, language):

    person_id = search_person(hero_name)

    if not person_id:
        return []

    data = api_get(
        f"/person/{person_id}/movie_credits"
    )

    if not data:
        return []

    movies = data.get("cast", [])
    selected_movies = []
    seen_ids = set()

    required_language = LANGUAGE_CODES[language]

    for movie in movies:

        movie_id = movie.get("id")

        if not movie_id or movie_id in seen_ids:
            continue

        # Original language filter
        if movie.get("original_language") != required_language:
            continue

        # Release date
        release_date = movie.get("release_date", "")

        if not release_date:
            continue

        # Exclude voice-only credits
        character = movie.get("character", "")

        if "voice" in character.lower():
            continue

        # Rough lead-role filter.
        # TMDB billing order is not proof of main-hero role.
        cast_order = movie.get("order", 999)

        if cast_order > 2:
            continue

        seen_ids.add(movie_id)
        selected_movies.append(movie)

    selected_movies.sort(
        key=lambda x: x.get("release_date", ""),
        reverse=True
    )

    return selected_movies


# ==========================================
# GET MOVIE DETAILS
# ==========================================

@st.cache_data(ttl=86400)
def get_movie_details(movie_id):

    return api_get(
        f"/movie/{movie_id}",
        {
            "append_to_response": "credits"
        }
    )


# ==========================================
# DISPLAY MOVIE DETAILS
# ==========================================

def show_movie_details(movie, hero_name):

    movie_id = movie["id"]

    details = get_movie_details(movie_id)

    if not details:
        st.warning("Movie details are temporarily unavailable.")
        return

    credits = details.get("credits", {})
    cast = credits.get("cast", [])

    st.markdown("### 🎬 Movie Information")

    col1, col2 = st.columns([1, 2])

    with col1:

        poster = details.get("poster_path")

        if poster:
            st.image(
                IMAGE_URL + poster,
                use_container_width=True
            )
        else:
            st.info("Poster not available")

    with col2:

        st.markdown(
            f"<div class='movie-title'>{details.get('title', 'Unknown')}</div>",
            unsafe_allow_html=True
        )

        st.write(
            "**Release Date:**",
            details.get("release_date", "Not available")
        )

        st.write(
            "**Original Language:**",
            details.get("original_language", "Unknown").upper()
        )

        st.write(
            "**Runtime:**",
            str(details.get("runtime") or "Not available") +
            (" minutes" if details.get("runtime") else "")
        )

        st.write(
            "**Rating:**",
            str(details.get("vote_average", "Not available"))
        )

        st.write(
            "**Overview:**",
            details.get("overview") or "Description not available."
        )

    st.divider()

    # Hero information
    st.markdown("### ⭐ Hero Information")

    st.write("**Hero:**", hero_name)

    hero_credits = [
        person for person in cast
        if person.get("name", "").lower() == hero_name.lower()
    ]

    if hero_credits:
        st.write(
            "**Character:**",
            hero_credits[0].get("character") or "Not available"
        )
    else:
        st.write("**Character:** Not available in TMDB cast data")

    # Female cast candidates
    st.markdown("### 👩 Female Cast")

    female_cast = [
        person for person in cast
        if person.get("gender") == 1
    ]

    if female_cast:

        for person in female_cast[:10]:
            st.write(
                f"• {person.get('name', 'Unknown')} "
                f"— {person.get('character') or 'Role unavailable'}"
            )

        st.caption(
            "These are female cast members, not necessarily verified heroines."
        )

    else:
        st.write("Female cast information not available.")

    # Male cast candidates
    st.markdown("### 👨 Other Male Cast")

    male_cast = [
        person for person in cast
        if person.get("gender") == 2
        and person.get("name", "").lower() != hero_name.lower()
    ]

    if male_cast:

        for person in male_cast[:12]:
            st.write(
                f"• {person.get('name', 'Unknown')} "
                f"— {person.get('character') or 'Role unavailable'}"
            )

        st.caption(
            "TMDB does not reliably identify which cast member is the villain."
        )

    else:
        st.write("Other male cast information not available.")


# ==========================================
# HEADER
# ==========================================

st.markdown(
    "<div class='main-title'>🎬 LANKEPRADEEP MOVIES</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='sub-title'>YOUR CINEMA. YOUR STARS.</div>",
    unsafe_allow_html=True
)


# ==========================================
# NAVIGATION BAR
# ==========================================

navigation = st.radio(
    "Navigation",
    [
        "🏠 Home",
        "🎥 Telugu Cinema",
        "🎞 Hindi Cinema"
    ],
    horizontal=True,
    label_visibility="collapsed"
)


# ==========================================
# HOME PAGE
# ==========================================

if navigation == "🏠 Home":

    st.markdown(
        """
        <div class="hero-box">

            <div class="welcome-title">
                WELCOME TO LANKE PRADEEP MOVIES
            </div>

            <h3>Discover movies of your favourite heroes!</h3>

            <p>
                Explore Telugu and Hindi cinema, discover movie posters,
                release years and cast information.
            </p>

        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("## 🌟 Explore Cinema")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🎥 Telugu Cinema")
        st.image(
            "https://placehold.co/600x350/17172a/f5c542?text=TELUGU+CINEMA",
            use_container_width=True
        )
        st.write("Explore your favourite Telugu heroes and movies.")

    with col2:
        st.markdown("### 🎞 Hindi Cinema")
        st.image(
            "https://placehold.co/600x350/17172a/f5c542?text=HINDI+CINEMA",
            use_container_width=True
        )
        st.write("Explore your favourite Hindi heroes and movies.")

    st.markdown("## ✨ Project Features")

    col1, col2, col3 = st.columns(3)

    col1.info("🎭 29 Heroes")
    col2.info("🎬 Movie Posters")
    col3.info("⭐ Cast Information")

    st.markdown(
        """
        <div class="hero-box">
            <h3 style="color:#f5c542;">How to use?</h3>
            <p>1. Select Telugu Cinema or Hindi Cinema.</p>
            <p>2. Choose your favourite hero.</p>
            <p>3. Tap Explore Movies.</p>
            <p>4. Select a movie to see its details.</p>
        </div>
        """,
        unsafe_allow_html=True
    )


# ==========================================
# TELUGU / HINDI CINEMA PAGE
# ==========================================

else:

    if "Telugu" in navigation:
        language = "Telugu"
        page_title = "🎥 TELUGU CINEMA"
    else:
        language = "Hindi"
        page_title = "🎞 HINDI CINEMA"

    st.markdown(
        f"<div class='section-title'>{page_title}</div>",
        unsafe_allow_html=True
    )

    st.write(
        f"Discover {language} movies of your favourite heroes."
    )

    selected_hero = st.selectbox(
        "⭐ Select Your Favourite Hero",
        HEROES[language]
    )

    st.markdown(
        f"""
        <div class="hero-box">
            <h2 style="color:#f5c542;">{selected_hero}</h2>
            <p>Explore the movie collection</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.button("🎬 EXPLORE MOVIES", use_container_width=True):

        with st.spinner(
            f"Loading {selected_hero} movies..."
        ):

            movies = get_hero_movies(
                selected_hero,
                language
            )

        if movies:

            st.success(
                f"Found {len(movies)} matching TMDB records."
            )

            st.caption(
                "This is a TMDB-based list, not a guaranteed complete "
                "or manually verified filmography. The lead-role filter "
                "uses billing order as an estimate."
            )

            st.markdown("## 🎞 Movie Collection")

            for index, movie in enumerate(movies):

                title = movie.get(
                    "title",
                    "Unknown Movie"
                )

                release_date = movie.get(
                    "release_date",
                    ""
                )

                year = (
                    release_date[:4]
                    if release_date
                    else "Year unknown"
                )

                character = movie.get(
                    "character",
                    "Not available"
                )

                with st.expander(
                    f"🎬 {title} ({year})"
                ):

                    col1, col2 = st.columns([1, 2])

                    with col1:

                        poster_path = movie.get(
                            "poster_path"
                        )

                        if poster_path:

                            st.image(
                                IMAGE_URL + poster_path,
                                use_container_width=True
                            )

                        else:
                            st.info("Poster not available")

                    with col2:

                        st.markdown(
                            f"<div class='movie-title'>{title}</div>",
                            unsafe_allow_html=True
                        )

                        st.write("**Year:**", year)

                        st.write(
                            "**Hero:**",
                            selected_hero
                        )

                        st.write(
                            "**Character:**",
                            character
                        )

                        st.write(
                            "**Language:**",
                            language
                        )

                    st.divider()

                    show_movie_details(
                        movie,
                        selected_hero
                    )

        else:

            st.warning(
                "No matching movie records found. "
                "TMDB may not have this hero's complete filmography."
            )


# ==========================================
# FOOTER
# ==========================================

st.markdown(
    """
    <div class="footer">
        <h3 style="color:#f5c542;">🎬 LANKE PRADEEP MOVIES</h3>
        <p>Created by LANKE PRADEEP| AI & ML Project</p>
        <p>Telugu Cinema • Hindi Cinema • Movie Recommendations</p>
    </div>
    """,
    unsafe_allow_html=True
)
