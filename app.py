
import streamlit as st
import requests

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="LANKEPRADEEP MOVIES",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==========================================
# NEW COLOUR THEME AND INTERFACE
# ==========================================

st.markdown("""
<style>

/* Background */
.stApp {
    background:
        radial-gradient(circle at 10% 5%, #30205b 0%, transparent 35%),
        radial-gradient(circle at 90% 90%, #102f52 0%, transparent 35%),
        linear-gradient(135deg, #080b18, #10152b, #080b18);
    color: #ffffff;
}

/* Header */
header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1350px;
    padding-top: 1.5rem;
    padding-bottom: 2rem;
}

/* Main brand */
.brand-title {
    color: #ffd166;
    text-align: center;
    font-size: clamp(13px, 3.5vw, 38px);
    font-weight: 900;
    letter-spacing: 1px;
    white-space: nowrap;
    margin-top: 10px;
    margin-bottom: 8px;
}

.brand-subtitle {
    text-align: center;
    color: #d8dced;
    font-size: 16px;
    letter-spacing: 4px;
    margin-bottom: 30px;
}

/* Navigation */
div[role="radiogroup"] {
    display: flex;
    justify-content: center;
    flex-wrap: wrap;
    gap: 10px;
    padding: 12px 0 22px 0;
}

div[role="radiogroup"] label {
    background: #202844;
    border: 1px solid #53638d;
    border-radius: 30px;
    padding: 9px 18px;
    color: white;
    font-weight: 800;
}

div[role="radiogroup"] label:has(input:checked) {
    background: linear-gradient(90deg, #8b5cf6, #3b82f6);
    border-color: #a78bfa;
    color: white;
}

/* Welcome box */
.welcome-box {
    background: linear-gradient(135deg, #24204b, #172d4c);
    border: 1px solid #8b75d7;
    border-radius: 22px;
    padding: 38px 15px;
    text-align: center;
    margin: 20px 0 35px 0;
    box-shadow: 0 12px 35px rgba(0,0,0,.3);
}

.welcome-title {
    color: #ffd166;
    font-size: clamp(12px, 3.4vw, 36px);
    font-weight: 900;
    white-space: nowrap;
    margin: 0 0 18px 0;
}

.welcome-text {
    color: #f1f5f9;
    font-size: 18px;
    line-height: 1.7;
}

/* Big cinema headings */
.cinema-heading {
    font-size: clamp(28px, 5vw, 46px);
    font-weight: 900;
    color: #ffd166;
    margin-top: 25px;
    margin-bottom: 20px;
    text-align: center;
}

/* Section headings */
.section-heading {
    font-size: 27px;
    color: #a78bfa;
    font-weight: 900;
    margin: 25px 0 18px 0;
}

/* Telugu and Hindi home cards */
.language-card {
    background: linear-gradient(145deg, #24204b, #142b49);
    border: 1px solid #6475a5;
    border-radius: 18px;
    padding: 28px 12px;
    text-align: center;
    min-height: 155px;
}

.language-card-title {
    color: #ffd166;
    font-size: clamp(20px, 3vw, 30px);
    font-weight: 900;
}

.language-card-text {
    color: #dce5f5;
    font-size: 15px;
}

/* Hero panel */
.hero-box {
    background: linear-gradient(135deg, #25214c, #172d4b);
    border: 1px solid #7865c4;
    border-radius: 18px;
    padding: 20px;
    text-align: center;
    margin: 18px 0;
}

.hero-name {
    color: #ffd166;
    font-size: 30px;
    font-weight: 900;
}

/* Movie cards */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #151d35;
    border: 1px solid #3e5078;
    border-radius: 16px;
    padding: 10px;
}

/* Movie title */
.movie-title {
    color: #ffd166;
    font-size: 19px;
    font-weight: 900;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(90deg, #7c3aed, #2563eb);
    color: white;
    border: 1px solid #9c8aff;
    border-radius: 12px;
    font-weight: 900;
    min-height: 45px;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #a78bfa, #60a5fa);
    color: #080b18;
    border-color: #ffffff;
}

/* Expanders */
div[data-testid="stExpander"] {
    background: #111a30;
    border: 1px solid #53638d;
    border-radius: 12px;
}

/* Select boxes */
div[data-baseweb="select"] {
    border-radius: 10px;
}

/* Footer */
.footer {
    text-align: center;
    color: #c5cee0;
    border-top: 1px solid #465477;
    padding: 25px 10px;
    margin-top: 45px;
}

.footer-title {
    color: #ffd166;
    font-size: 23px;
    font-weight: 900;
}

/* Mobile */
@media(max-width: 600px) {
    .block-container {
        padding-left: 12px;
        padding-right: 12px;
    }

    .brand-subtitle {
        font-size: 11px;
        letter-spacing: 2px;
    }

    .welcome-box {
        padding: 28px 8px;
    }

    .welcome-title {
        font-size: clamp(10px, 3.1vw, 18px);
    }

    div[role="radiogroup"] {
        justify-content: flex-start;
        overflow-x: auto;
        flex-wrap: nowrap;
    }

    div[role="radiogroup"] label {
        white-space: nowrap;
        flex-shrink: 0;
    }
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

BASE_URL = "https://api.themoviedb.org/3"
IMAGE_URL = "https://image.tmdb.org/t/p/w500"


# ==========================================
# TMDB API
# ==========================================

def get_api_key():
    try:
        return st.secrets["TMDB_API_KEY"]
    except Exception:
        return None


def api_get(endpoint, params=None):

    api_key = get_api_key()

    if not api_key:
        return None

    params = (params or {}).copy()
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

        if movie.get("original_language") != required_language:
            continue

        release_date = movie.get("release_date", "")

        if not release_date:
            continue

        character = movie.get("character", "")

        if "voice" in character.lower():
            continue

        # Approximate lead-role filter
        if movie.get("order", 999) > 2:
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

    details = get_movie_details(movie["id"])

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

        runtime = details.get("runtime")

        st.write(
            "**Runtime:**",
            f"{runtime} minutes" if runtime else "Not available"
        )

        st.write(
            "**Rating:**",
            details.get("vote_average", "Not available")
        )

        st.write(
            "**Overview:**",
            details.get("overview") or "Description not available."
        )

    st.divider()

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

    st.markdown("### 👩 Female Cast")

    female_cast = [
        person for person in cast
        if person.get("gender") == 1
    ]

    if female_cast:
        for person in female_cast[:10]:
            st.write(
                f"• {person.get('name', 'Unknown')} — "
                f"{person.get('character') or 'Role unavailable'}"
            )

        st.caption(
            "These are female cast members, not necessarily verified heroines."
        )
    else:
        st.write("Female cast information not available.")

    st.markdown("### 👨 Other Male Cast")

    male_cast = [
        person for person in cast
        if person.get("gender") == 2
        and person.get("name", "").lower() != hero_name.lower()
    ]

    if male_cast:
        for person in male_cast[:12]:
            st.write(
                f"• {person.get('name', 'Unknown')} — "
                f"{person.get('character') or 'Role unavailable'}"
            )

        st.caption(
            "TMDB does not reliably identify which cast member is the villain."
        )
    else:
        st.write("Other male cast information not available.")


# ==========================================
# MAIN BRAND HEADER
# ==========================================

st.markdown(
    '<div class="brand-title">🎬 LANKEPRADEEP MOVIES</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="brand-subtitle">YOUR CINEMA. YOUR STARS.</div>',
    unsafe_allow_html=True
)


# ==========================================
# NAVIGATION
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

    st.markdown("""
    <div class="welcome-box">
        <h1 class="welcome-title">
            WELCOME TO LANKEPRADEEP MOVIES
        </h1>
        <div class="welcome-text">
            Discover movies of your favourite heroes!
            <br>
            Explore Telugu and Hindi cinema, movie posters,
            release years and cast information.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-heading">✨ EXPLORE CINEMA</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="language-card">
            <div style="font-size:42px;">🎥</div>
            <div class="language-card-title">TELUGU CINEMA</div>
            <div class="language-card-text">
                Explore your favourite Telugu heroes and movies
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="language-card">
            <div style="font-size:42px;">🎞</div>
            <div class="language-card-title">HINDI CINEMA</div>
            <div class="language-card-text">
                Explore your favourite Hindi heroes and movies
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-heading">⭐ PROJECT FEATURES</div>',
        unsafe_allow_html=True
    )

    f1, f2, f3 = st.columns(3)

    with f1:
        st.info("🎭 29 Heroes")

    with f2:
        st.info("🎬 Movie Posters")

    with f3:
        st.info("⭐ Cast Information")

    st.markdown(
        '<div class="section-heading">📌 HOW TO USE</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="hero-box" style="text-align:left;">
        <p>1. Select Telugu Cinema or Hindi Cinema.</p>
        <p>2. Choose your favourite hero.</p>
        <p>3. Tap Explore Movies.</p>
        <p>4. Select a movie to view its details.</p>
    </div>
    """, unsafe_allow_html=True)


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
        f'<div class="cinema-heading">{page_title}</div>',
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
            <div class="hero-name">{selected_hero}</div>
            <p>Your favourite star. Your favourite movies.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.button("🎬 EXPLORE MOVIES", use_container_width=True):

        with st.spinner(f"Loading {selected_hero} movies..."):

            movies = get_hero_movies(
                selected_hero,
                language
            )

        if movies:

            st.success(
                f"Found {len(movies)} matching TMDB records."
            )

            st.caption(
                "TMDB filmographies may be incomplete. The billing-order "
                "filter is an estimate, not proof of a main-hero role."
            )

            st.markdown(
                '<div class="section-heading">🎞 MOVIE COLLECTION</div>',
                unsafe_allow_html=True
            )

            # Three vertical posters per row
            for start in range(0, len(movies), 3):

                movie_columns = st.columns(3)

                for index, movie in enumerate(movies[start:start + 3]):

                    with movie_columns[index]:

                        title = movie.get("title", "Unknown Movie")
                        release_date = movie.get("release_date", "")
                        year = release_date[:4] if release_date else "Year unknown"
                        poster_path = movie.get("poster_path")
                        character = movie.get("character") or "Not available"

                        with st.container(border=True):

                            if poster_path:
                                st.image(
                                    IMAGE_URL + poster_path,
                                    use_container_width=True
                                )
                            else:
                                st.info("Poster not available")

                            st.markdown(
                                f"<div class='movie-title'>{title}</div>",
                                unsafe_allow_html=True
                            )

                            st.write(f"📅 {year}")
                            st.write(f"⭐ {selected_hero}")

                            with st.expander("View Movie Details"):

                                st.write("**Character:**", character)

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

st.markdown("""
<div class="footer">
    <div class="footer-title">🎬 LANKEPRADEEP MOVIES</div>
    <p>Created by Pradeep | AI & ML Project</p>
    <p>Telugu Cinema • Hindi Cinema • Movie Collection</p>
</div>
""", unsafe_allow_html=True)
