
import streamlit as st
import requests
import textwrap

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
# PROFESSIONAL CSS DESIGN
# ==========================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background:
        radial-gradient(ellipse at top, #202744 0%, transparent 55%),
        linear-gradient(135deg, #080b14, #111827 55%, #080b14);
    color: #f8fafc;
}

/* Hide Streamlit header */
header[data-testid="stHeader"] {
    background: transparent;
}

/* Main content */
.block-container {
    max-width: 1350px;
    padding-top: 1.5rem;
    padding-bottom: 2rem;
}

/* Brand */
.brand-title {
    text-align: center;
    color: #f5c542;
    font-size: clamp(16px, 4vw, 42px);
    font-weight: 900;
    letter-spacing: 1.5px;
    white-space: nowrap;
    margin: 5px 0 0 0;
}

.brand-subtitle {
    text-align: center;
    color: #cbd5e1;
    font-size: 14px;
    letter-spacing: 4px;
    margin-bottom: 25px;
}

/* Navigation */
div[role="radiogroup"] {
    display: flex;
    flex-wrap: nowrap !important;
    justify-content: center;
    gap: 8px;
    overflow-x: auto;
    padding: 10px 2px 16px 2px;
}

div[role="radiogroup"] label {
    background: #20263a;
    border: 1px solid #39435d;
    border-radius: 30px;
    padding: 8px 15px;
    white-space: nowrap;
    color: white;
    font-weight: 700;
    flex-shrink: 0;
}

div[role="radiogroup"] label:has(input:checked) {
    background: linear-gradient(90deg, #b88618, #f5d36a);
    color: #111827;
    border-color: #f5c542;
}

/* Welcome banner */
.welcome-banner {
    background:
        linear-gradient(115deg, rgba(30,41,68,.98), rgba(17,24,39,.97));
    border: 1px solid #485474;
    border-radius: 22px;
    padding: 35px 20px;
    text-align: center;
    margin: 15px 0 30px 0;
    box-shadow: 0 15px 45px rgba(0,0,0,.25);
}

.welcome-heading {
    color: #f5c542;
    font-size: clamp(13px, 3.5vw, 34px);
    font-weight: 900;
    white-space: nowrap;
    margin: 0 0 15px 0;
}

.welcome-description {
    color: #dbe3f0;
    font-size: 16px;
    line-height: 1.7;
}

/* Section headings */
.section-heading {
    color: #f5c542;
    font-size: 25px;
    font-weight: 900;
    margin: 25px 0 15px 0;
}

.small-heading {
    color: #f5d36a;
    font-size: 19px;
    font-weight: 800;
}

/* Feature cards */
.feature-card {
    background: #171e31;
    border: 1px solid #35415e;
    border-radius: 16px;
    padding: 20px 12px;
    text-align: center;
    min-height: 125px;
}

.feature-icon {
    font-size: 30px;
    margin-bottom: 8px;
}

.feature-name {
    color: #f5c542;
    font-size: 16px;
    font-weight: 800;
}

.feature-info {
    color: #cbd5e1;
    font-size: 13px;
}

/* Hero selection panel */
.hero-panel {
    background: #171e31;
    border: 1px solid #465371;
    border-radius: 18px;
    padding: 20px;
    text-align: center;
    margin: 15px 0;
}

.hero-name {
    color: #f5c542;
    font-size: 26px;
    font-weight: 900;
}

/* Movie cards */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #171e31;
    border: 1px solid #35415e;
    border-radius: 15px;
    padding: 10px;
}

/* Images */
div[data-testid="stImage"] img {
    border-radius: 12px;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(100deg, #b88618, #f5d36a);
    color: #111827;
    border: none;
    border-radius: 10px;
    font-weight: 900;
    min-height: 43px;
    transition: .2s ease;
}

.stButton > button:hover {
    background: #fff0b3;
    color: #111827;
    border: none;
}

/* Expanders */
div[data-testid="stExpander"] {
    background: #111827;
    border: 1px solid #39435d;
    border-radius: 12px;
}

/* Select box */
div[data-baseweb="select"] {
    border-radius: 10px;
}

/* Footer */
.footer {
    text-align: center;
    color: #aab3c5;
    border-top: 1px solid #35415e;
    padding: 25px 10px;
    margin-top: 45px;
}

.footer-brand {
    color: #f5c542;
    font-size: 22px;
    font-weight: 900;
}

/* Mobile adjustments */
@media(max-width: 600px) {
    .block-container {
        padding-left: 12px;
        padding-right: 12px;
    }

    .brand-subtitle {
        letter-spacing: 2px;
        font-size: 11px;
    }

    .welcome-banner {
        padding: 25px 8px;
    }

    .welcome-heading {
        font-size: clamp(10px, 3.2vw, 18px);
    }

    div[role="radiogroup"] {
        justify-content: flex-start;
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
# API CONNECTION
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

    exact = [
        p for p in results
        if p.get("name", "").lower() == hero_name.lower()
    ]

    if exact:
        return exact[0]["id"]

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

    selected = []
    seen = set()

    for movie in data.get("cast", []):

        movie_id = movie.get("id")

        if not movie_id or movie_id in seen:
            continue

        if movie.get("original_language") != LANGUAGE_CODES[language]:
            continue

        if not movie.get("release_date"):
            continue

        character = movie.get("character", "")

        if "voice" in character.lower():
            continue

        # Approximate lead-role filter only
        if movie.get("order", 999) > 2:
            continue

        seen.add(movie_id)
        selected.append(movie)

    selected.sort(
        key=lambda m: m.get("release_date", ""),
        reverse=True
    )

    return selected


# ==========================================
# GET MOVIE DETAILS
# ==========================================

@st.cache_data(ttl=86400)
def get_movie_details(movie_id):

    return api_get(
        f"/movie/{movie_id}",
        {"append_to_response": "credits"}
    )


# ==========================================
# MOVIE DETAILS
# ==========================================

def show_movie_details(movie, hero_name):

    details = get_movie_details(movie["id"])

    if not details:
        st.warning("Movie details are unavailable right now.")
        return

    credits = details.get("credits", {})
    cast = credits.get("cast", [])

    st.markdown("### 🎬 Movie Overview")

    st.write(
        details.get("overview") or
        "Movie description is not available."
    )

    col1, col2 = st.columns(2)

    with col1:
        st.write("**Release date**")
        st.write(details.get("release_date", "Not available"))

        st.write("**Runtime**")
        runtime = details.get("runtime")
        st.write(f"{runtime} minutes" if runtime else "Not available")

    with col2:
        st.write("**Language**")
        st.write(details.get("original_language", "").upper())

        st.write("**TMDB rating**")
        st.write(details.get("vote_average", "Not available"))

    st.divider()

    st.markdown("### ⭐ Hero")

    st.write(f"**{hero_name}**")

    hero_cast = [
        p for p in cast
        if p.get("name", "").lower() == hero_name.lower()
    ]

    if hero_cast:
        st.write(
            "Character:",
            hero_cast[0].get("character") or "Not available"
        )
    else:
        st.write("Hero character information not available.")

    st.markdown("### 👩 Female Cast")

    female_cast = [
        p for p in cast if p.get("gender") == 1
    ]

    if female_cast:
        for person in female_cast[:10]:
            st.write(
                f"• {person.get('name', 'Unknown')} — "
                f"{person.get('character') or 'Role unavailable'}"
            )
        st.caption(
            "Female cast members are listed; heroine roles are not verified."
        )
    else:
        st.write("Female cast information not available.")

    st.markdown("### 👨 Other Male Cast")

    male_cast = [
        p for p in cast
        if p.get("gender") == 2
        and p.get("name", "").lower() != hero_name.lower()
    ]

    if male_cast:
        for person in male_cast[:12]:
            st.write(
                f"• {person.get('name', 'Unknown')} — "
                f"{person.get('character') or 'Role unavailable'}"
            )
        st.caption(
            "The villain is not reliably identified by TMDB."
        )
    else:
        st.write("Other male cast information not available.")


# ==========================================
# BRAND HEADER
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
    "Main navigation",
    [
        "🏠 HOME",
        "🎥 TELUGU CINEMA",
        "🎞 HINDI CINEMA"
    ],
    horizontal=True,
    label_visibility="collapsed"
)


# ==========================================
# HOME PAGE
# ==========================================

if navigation == "🏠 HOME":

    welcome = textwrap.dedent("""
    <div class="welcome-banner">
        <h1 class="welcome-heading">
            WELCOME TO LANKEPRADEEP MOVIES
        </h1>
        <div class="welcome-description">
            Discover movies of your favourite heroes.
            <br>
            Explore Telugu and Hindi cinema in one place.
        </div>
    </div>
    """)

    st.markdown(welcome, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-heading">✨ EXPLORE CINEMA</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.image(
                "https://placehold.co/700x350/171e31/f5c542?text=TELUGU+CINEMA",
                use_container_width=True
            )
            st.markdown("### 🎥 Telugu Cinema")
            st.write("Explore popular Telugu movie heroes.")
            if st.button("Explore Telugu", key="home_telugu",
                         use_container_width=True):
                st.session_state["navigation"] = "🎥 TELUGU CINEMA"
                st.rerun()

    with col2:
        with st.container(border=True):
            st.image(
                "https://placehold.co/700x350/171e31/f5c542?text=HINDI+CINEMA",
                use_container_width=True
            )
            st.markdown("### 🎞 Hindi Cinema")
            st.write("Explore popular Hindi movie heroes.")
            if st.button("Explore Hindi", key="home_hindi",
                         use_container_width=True):
                st.session_state["navigation"] = "🎞 HINDI CINEMA"
                st.rerun()

    st.markdown(
        '<div class="section-heading">⭐ PROJECT FEATURES</div>',
        unsafe_allow_html=True
    )

    f1, f2, f3 = st.columns(3)

    with f1:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🎭</div>
            <div class="feature-name">29 Heroes</div>
            <div class="feature-info">Telugu and Hindi stars</div>
        </div>
        """, unsafe_allow_html=True)

    with f2:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🎬</div>
            <div class="feature-name">Movie Posters</div>
            <div class="feature-info">Vertical poster display</div>
        </div>
        """, unsafe_allow_html=True)

    with f3:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">⭐</div>
            <div class="feature-name">Movie Details</div>
            <div class="feature-info">Cast and information</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-heading">📌 HOW TO USE</div>',
        unsafe_allow_html=True
    )

    st.info(
        "1. Select Telugu Cinema or Hindi Cinema.\n\n"
        "2. Choose your favourite hero.\n\n"
        "3. Tap Explore Movies.\n\n"
        "4. Open a movie to see its details."
    )


# ==========================================
# CINEMA PAGES
# ==========================================

else:

    if "TELUGU" in navigation:
        language = "Telugu"
        page_title = "🎥 TELUGU CINEMA"
    else:
        language = "Hindi"
        page_title = "🎞 HINDI CINEMA"

    st.markdown(
        f'<div class="section-heading">{page_title}</div>',
        unsafe_allow_html=True
    )

    st.write(
        f"Discover {language} movies of your favourite stars."
    )

    selected_hero = st.selectbox(
        "⭐ Choose your favourite hero",
        HEROES[language],
        key=f"hero_{language}"
    )

    st.markdown(
        f"""
        <div class="hero-panel">
            <div class="hero-name">{selected_hero}</div>
            <p style="color:#cbd5e1;">
                Your favourite star. Your favourite movies.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.button(
        "🎬 EXPLORE MOVIES",
        use_container_width=True
    ):

        with st.spinner(
            f"Finding movies of {selected_hero}..."
        ):
            st.session_state["loaded_movies"] = get_hero_movies(
                selected_hero,
                language
            )
            st.session_state["loaded_hero"] = selected_hero
            st.session_state["loaded_language"] = language

    # Keep results visible after opening a movie
    if (
        st.session_state.get("loaded_hero") == selected_hero
        and st.session_state.get("loaded_language") == language
    ):

        movies = st.session_state.get("loaded_movies", [])

        if movies:

            st.success(
                f"{len(movies)} matching TMDB records found."
            )

            st.caption(
                "TMDB results may be incomplete. Billing order is only "
                "an estimate of lead roles, not a verified main-hero list."
            )

            st.markdown(
                '<div class="section-heading">🎞 MOVIE COLLECTION</div>',
                unsafe_allow_html=True
            )

            # Vertical movie poster cards
            for start in range(0, len(movies), 3):

                movie_columns = st.columns(3)

                for column_index, movie in enumerate(
                    movies[start:start + 3]
                ):

                    with movie_columns[column_index]:

                        title = movie.get("title", "Unknown Movie")
                        release_date = movie.get("release_date", "")
                        year = release_date[:4] if release_date else "Year unknown"
                        poster = movie.get("poster_path")
                        character = movie.get("character") or "Not available"

                        with st.container(border=True):

                            if poster:
                                st.image(
                                    IMAGE_URL + poster,
                                    use_container_width=True
                                )
                            else:
                                st.info("Poster not available")

                            st.markdown(
                                f'<div class="small-heading">{title}</div>',
                                unsafe_allow_html=True
                            )

                            st.caption(f"📅 {year}")

                            st.caption(f"⭐ {selected_hero}")

                            with st.expander("View movie details"):
                                st.write("**Character:**", character)
                                show_movie_details(
                                    movie,
                                    selected_hero
                                )

        else:
            st.warning(
                "No matching movies found in TMDB for this hero."
            )


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="footer">
    <div class="footer-brand">🎬 LANKEPRADEEP MOVIES</div>
    <p>Created by Pradeep | AI & ML Project</p>
    <p>Telugu Cinema &nbsp; • &nbsp; Hindi Cinema</p>
    <p>© LANKEPRADEEP MOVIES</p>
</div>
""", unsafe_allow_html=True)
