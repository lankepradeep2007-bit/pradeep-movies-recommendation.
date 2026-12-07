
import streamlit as st
import requests

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="LANKE PRADEEP Movies Recommendation",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

BASE_URL = "https://api.themoviedb.org/3"
IMAGE_URL = "https://image.tmdb.org/t/p/w500"

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #080b14, #171729, #080b14);
    color: white;
}

.block-container {
    max-width: 1500px;
    padding-top: 1.5rem;
}

.main-title {
    text-align: center;
    font-size: 40px;
    font-weight: 900;
    color: #f5c542;
    letter-spacing: 2px;
}

.sub-title {
    text-align: center;
    color: #dddddd;
    font-size: 16px;
    margin-bottom: 25px;
}

.section-title {
    color: #f5c542;
    font-size: 25px;
    font-weight: bold;
    margin-top: 25px;
}

.movie-name {
    color: #f5c542;
    font-size: 15px;
    font-weight: bold;
    min-height: 45px;
}

.hero-box {
    background: #191c2c;
    border: 1px solid #34384c;
    border-radius: 15px;
    padding: 20px;
    text-align: center;
    margin: 15px 0;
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
    color: #111111;
    border: none;
    border-radius: 9px;
    font-weight: bold;
    width: 100%;
    min-height: 38px;
}

.stButton > button:hover {
    background: white;
    color: black;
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
# SEARCH HERO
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
        person for person in results
        if person.get("name", "").lower()
        == hero_name.lower()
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

    required_language = LANGUAGE_CODES[language]

    movies = []
    seen_ids = set()

    for movie in data.get("cast", []):

        movie_id = movie.get("id")

        if not movie_id or movie_id in seen_ids:
            continue

        if movie.get("original_language") != required_language:
            continue

        if not movie.get("release_date"):
            continue

        character = movie.get("character", "")

        if "voice" in character.lower():
            continue

        # Approximate lead-role filter only
        if movie.get("order", 999) > 2:
            continue

        seen_ids.add(movie_id)
        movies.append(movie)

    movies.sort(
        key=lambda item: item.get("release_date", ""),
        reverse=True
    )

    return movies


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
# MOVIE DETAILS DISPLAY
# ==========================================

def show_movie_details(movie_id, hero_name):

    details = get_movie_details(movie_id)

    if not details:
        st.error("Movie details are unavailable.")
        return

    cast = details.get(
        "credits", {}
    ).get("cast", [])

    st.markdown("---")
    st.markdown(
        "<div class='section-title'>🎬 MOVIE DETAILS</div>",
        unsafe_allow_html=True
    )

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

        st.subheader(details.get("title", "Unknown Movie"))

        st.write(
            "**Release Date:**",
            details.get("release_date") or "Not available"
        )

        st.write(
            "**Language:**",
            details.get("original_language", "Unknown").upper()
        )

        st.write(
            "**Runtime:**",
            f"{details.get('runtime')} minutes"
            if details.get("runtime")
            else "Not available"
        )

        st.write(
            "**Rating:**",
            details.get("vote_average", "Not available")
        )

        st.write(
            "**Overview:**",
            details.get("overview") or "Description unavailable."
        )

    st.markdown("### ⭐ Hero")

    st.write("**Hero Name:**", hero_name)

    hero_cast = [
        person for person in cast
        if person.get("name", "").lower()
        == hero_name.lower()
    ]

    if hero_cast:
        st.write(
            "**Character:**",
            hero_cast[0].get("character") or "Not available"
        )
    else:
        st.write("Character information unavailable.")

    st.markdown("### 👩 Female Cast")

    female_cast = [
        person for person in cast
        if person.get("gender") == 1
    ]

    if female_cast:
        for person in female_cast[:10]:
            st.write(
                f"• {person.get('name')} — "
                f"{person.get('character') or 'Role unavailable'}"
            )

        st.caption(
            "These are female cast members, not verified heroine roles."
        )
    else:
        st.write("Female cast information unavailable.")

    st.markdown("### 👨 Other Male Cast")

    male_cast = [
        person for person in cast
        if person.get("gender") == 2
        and person.get("name", "").lower()
        != hero_name.lower()
    ]

    if male_cast:
        for person in male_cast[:12]:
            st.write(
                f"• {person.get('name')} — "
                f"{person.get('character') or 'Role unavailable'}"
            )

        st.caption(
            "TMDB does not reliably identify villain roles."
        )
    else:
        st.write("Other male cast information unavailable.")


# ==========================================
# HORIZONTAL MOVIE CARDS
# ==========================================

def display_movie_grid(movies, hero_name):

    st.markdown("### 🎞 MOVIE COLLECTION")

    st.caption(
        "Browse movies horizontally. Select View Details to see more."
    )

    for start in range(0, len(movies), 5):

        movie_row = movies[start:start + 5]
        columns = st.columns(5)

        for index, movie in enumerate(movie_row):

            with columns[index]:

                poster = movie.get("poster_path")

                if poster:
                    st.image(
                        IMAGE_URL + poster,
                        use_container_width=True
                    )
                else:
                    st.markdown(
                        """
                        <div style="
                            height:220px;
                            background:#25283a;
                            display:flex;
                            align-items:center;
                            justify-content:center;
                            border-radius:10px;
                            color:#f5c542;">
                            🎬 No Poster
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                title = movie.get("title", "Unknown Movie")

                release_date = movie.get("release_date", "")
                year = release_date[:4] if release_date else "Unknown"

                st.markdown(
                    f"<div class='movie-name'>{title}</div>",
                    unsafe_allow_html=True
                )

                st.caption(f"📅 {year}")

                if st.button(
                    "View Details",
                    key=f"movie_{movie['id']}"
                ):
                    st.session_state.selected_movie = movie["id"]
                    st.session_state.selected_hero = hero_name

                    st.rerun()

        st.markdown("<br>", unsafe_allow_html=True)


# ==========================================
# WEBSITE HEADER
# ==========================================

st.markdown(
    "<div class='main-title'>🎬 PRADEEP MOVIES</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='sub-title'>YOUR CINEMA. YOUR STARS.</div>",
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


# Reset selected movie when changing page
current_page = navigation

if st.session_state.get("previous_page") != current_page:
    st.session_state.pop("selected_movie", None)
    st.session_state.pop("selected_hero", None)
    st.session_state.previous_page = current_page


# ==========================================
# HOME PAGE
# ==========================================

if navigation == "🏠 Home":

    st.markdown(
        """
        <div class="hero-box">
            <h1 style="color:#f5c542;">
                WELCOME TO PRADEEP MOVIES
            </h1>
            <h3>Discover Movies of Your Favourite Heroes!</h3>
            <p>
                Explore Telugu and Hindi cinema in a modern movie experience.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("## 🌟 EXPLORE CINEMA")

    col1, col2 = st.columns(2)

    with col1:
        st.image(
            "https://placehold.co/600x300/17172a/f5c542?text=TELUGU+CINEMA",
            use_container_width=True
        )
        st.subheader("🎥 Telugu Cinema")
        st.write("Discover your favourite Telugu heroes.")

    with col2:
        st.image(
            "https://placehold.co/600x300/17172a/f5c542?text=HINDI+CINEMA",
            use_container_width=True
        )
        st.subheader("🎞 Hindi Cinema")
        st.write("Discover your favourite Hindi heroes.")

    st.markdown("## ✨ PROJECT FEATURES")

    c1, c2, c3 = st.columns(3)

    c1.info("🎭 29 Heroes")
    c2.info("🎬 Movie Posters")
    c3.info("⭐ Cast Details")

    st.markdown(
        """
        <div class="hero-box">
            <h3 style="color:#f5c542;">HOW TO USE</h3>
            <p>1. Select your cinema language.</p>
            <p>2. Choose your favourite hero.</p>
            <p>3. Explore the horizontal movie collection.</p>
            <p>4. Tap View Details to see movie information.</p>
        </div>
        """,
        unsafe_allow_html=True
    )


# ==========================================
# CINEMA PAGES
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
        f"Explore {language} movies of your favourite heroes."
    )

    selected_hero = st.selectbox(
        "⭐ Select Your Favourite Hero",
        HEROES[language]
    )

    st.markdown(
        f"""
        <div class="hero-box">
            <h2 style="color:#f5c542;">{selected_hero}</h2>
            <p>Discover the movie collection</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.button(
        "🎬 EXPLORE MOVIES",
        use_container_width=True
    ):

        with st.spinner("Loading movie collection..."):

            movies = get_hero_movies(
                selected_hero,
                language
            )

        st.session_state.movie_results = movies
        st.session_state.movie_hero = selected_hero
        st.session_state.movie_language = language
        st.session_state.pop("selected_movie", None)

    if (
        st.session_state.get("movie_hero") == selected_hero
        and st.session_state.get("movie_language") == language
    ):

        movies = st.session_state.get("movie_results", [])

        if movies:

            st.success(
                f"Found {len(movies)} matching TMDB records."
            )

            st.caption(
                "TMDB records may be incomplete. Billing order is only "
                "an approximate lead-role filter, not verified proof "
                "that an actor played the main hero."
            )

            display_movie_grid(
                movies,
                selected_hero
            )

        else:

            st.warning(
                "No matching movies found in TMDB."
            )

    # Selected movie details
    if (
        st.session_state.get("selected_movie")
        and st.session_state.get("selected_hero") == selected_hero
    ):

        show_movie_details(
            st.session_state.selected_movie,
            selected_hero
        )

        if st.button("✖ Close Movie Details"):
            st.session_state.pop("selected_movie", None)
            st.rerun()


# ==========================================
# FOOTER
# ==========================================

st.markdown(
    """
    <div class="footer">
        <h3 style="color:#f5c542;">🎬 PRADEEP MOVIES WORLD</h3>
        <p>Created by LANKE PRADEEP| AI & ML Project</p>
        <p>Telugu Cinema • Hindi Cinema • Movie Recommendations</p>
    </div>
    """,
    unsafe_allow_html=True
)
