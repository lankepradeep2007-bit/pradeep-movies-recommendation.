
import streamlit as st
import requests

# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title=" LANKE PRADEEP Movies World",
    page_icon="🎬",
    layout="wide"
)

# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg,#10101c,#211b32);
    color: white;
}
.main .block-container {
    padding-top: 1.5rem;
    max-width: 1200px;
}
h1, h2, h3 {
    color: #f5c451 !important;
}
.nav-title {
    background: linear-gradient(100deg,#171728,#493047);
    border: 1px solid #d6a844;
    padding: 25px;
    border-radius: 18px;
    text-align: center;
    margin-bottom: 20px;
}
.nav-title h1 {
    color: #ffd166 !important;
    margin: 0;
}
.nav-title p {
    color: white;
    margin: 8px 0 0;
}
div[role="radiogroup"] {
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
}
div[role="radiogroup"] label {
    background: #302941;
    padding: 10px 18px;
    border-radius: 12px;
    border: 1px solid #bd954a;
}
.stButton button {
    background: linear-gradient(90deg,#b52b35,#e29b35);
    color: white;
    border: none;
    border-radius: 12px;
    font-weight: bold;
    min-height: 45px;
}
.stButton button:hover {
    border: 1px solid #ffd166;
    color: white;
}
div[data-testid="stExpander"] {
    background: #252238;
    border: 1px solid #92713b;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HERO DATABASE ----------------

HEROES = {
    "Telugu": [
        "Prabhas", "Allu Arjun", "Jr NTR", "Ram Charan",
        "Mahesh Babu", "Pawan Kalyan", "Chiranjeevi",
        "Nani", "Vijay Deverakonda", "Ravi Teja",
        "Nagarjuna", "Venkatesh", "Ram Pothineni",
        "Naga Chaitanya", "Balakrishna"
    ],
    "Hindi": [
        "Shah Rukh Khan", "Salman Khan", "Aamir Khan",
        "Hrithik Roshan", "Akshay Kumar", "Ranbir Kapoor",
        "Ranveer Singh", "Ajay Devgn", "Varun Dhawan",
        "Tiger Shroff", "Kartik Aaryan", "Shahid Kapoor",
        "Saif Ali Khan", "Sanjay Dutt"
    ]
}

LANGUAGE_CODES = {
    "Telugu": "te",
    "Hindi": "hi"
}

# Verified heroine/villain records can be added here.
# Format:
# VERIFIED_ROLES = {
#     12345: {
#         "heroine": ("Actress", "Character"),
#         "villain": ("Actor", "Character")
#     }
# }

VERIFIED_ROLES = {}

# ---------------- TMDB API ----------------

def get_api_key():
    try:
        return st.secrets["TMDB_API_KEY"]
    except Exception:
        return None


def api_get(endpoint, params):
    response = requests.get(
        "https://api.themoviedb.org/3/" + endpoint,
        params=params,
        timeout=25
    )
    response.raise_for_status()
    return response.json()


@st.cache_data(ttl=3600)
def search_person(api_key, hero):
    data = api_get(
        "search/person",
        {
            "api_key": api_key,
            "query": hero
        }
    )
    results = data.get("results", [])
    return results[0] if results else None


@st.cache_data(ttl=3600)
def get_movies(api_key, person_id, language):
    data = api_get(
        f"person/{person_id}/movie_credits",
        {"api_key": api_key}
    )

    movies = {}

    for movie in data.get("cast", []):
        if movie.get("original_language") != language:
            continue

        if not movie.get("release_date"):
            continue

        character = movie.get("character", "")

        # Exclude voice-only credits
        if "voice" in character.lower():
            continue

        # Exclude higher billing-order credits only.
        # This is a candidate filter, not proof of a lead role.
        if movie.get("order", 999) > 2:
            continue

        movies[movie["id"]] = movie

    return sorted(
        movies.values(),
        key=lambda x: x.get("release_date", ""),
        reverse=True
    )


@st.cache_data(ttl=3600)
def get_movie_details(api_key, movie_id):
    return api_get(
        f"movie/{movie_id}",
        {
            "api_key": api_key,
            "append_to_response": "credits"
        }
    )

# ---------------- MOVIE DETAILS ----------------

def show_details(api_key, movie, hero):
    details = get_movie_details(api_key, movie["id"])

    cast = details.get("credits", {}).get("cast", [])
    roles = VERIFIED_ROLES.get(movie["id"], {})

    st.markdown("### ⭐ HERO")
    st.write("**Actor:**", hero)
    st.write(
        "**Character:**",
        movie.get("character") or "Not available"
    )

    st.markdown("### 🌸 HEROINE")

    heroine = roles.get("heroine")

    if heroine:
        st.write("**Actress:**", heroine[0])
        st.write("**Character:**", heroine[1])
    else:
        st.info("Heroine role not verified.")

        female_cast = [
            person for person in cast
            if person.get("gender") == 1
        ]

        for person in female_cast[:5]:
            st.write(
                f"• {person.get('name')} — "
                f"{person.get('character') or 'Not available'}"
            )

    st.markdown("### 🦹 VILLAIN")

    villain = roles.get("villain")

    if villain:
        st.write("**Actor:**", villain[0])
        st.write("**Character:**", villain[1])
    else:
        st.info("Villain role not verified.")

    st.markdown("### 🎭 OTHER CAST")

    for person in cast[:15]:
        st.write(
            f"• {person.get('name', 'Unknown')} — "
            f"{person.get('character') or 'Not available'}"
        )

# ---------------- NAVIGATION ----------------

st.markdown("""
<div class="nav-title">
<h1>🎬 LANKE PRADEEP MOVIES WORLD</h1>
<p>Discover Your Favourite Heroes and Their Cinema 🍿</p>
</div>
""", unsafe_allow_html=True)

page = st.radio(
    "Navigation",
    [
        "🏠 Home",
        "🎥 Telugu Movies",
        "🎞 Hindi Movies"
    ],
    horizontal=True,
    label_visibility="collapsed"
)

if page == "🏠 Home":
    st.markdown("## 🍿 Welcome to Movie World!")
    st.write(
        "Explore Telugu and Hindi movies of your favourite heroes."
    )

    st.info(
        "Choose Telugu Movies or Hindi Movies from the navigation bar."
    )

    st.markdown("### 🌟 Explore Cinema")
    st.write("🎥 Telugu Cinema")
    st.write("🎞 Hindi Cinema")
    st.write("⭐ Hero movie recommendations")
    st.stop()

language = (
    "Telugu" if page == "🎥 Telugu Movies"
    else "Hindi"
)

# ---------------- HERO SELECTION ----------------

st.markdown(f"## 🌟 {language} Cinema")

hero = st.selectbox(
    "⭐ Select Your Favourite Hero",
    HEROES[language]
)

api_key = get_api_key()

if not api_key:
    st.error(
        "TMDB API key missing. Add TMDB_API_KEY in "
        "Streamlit Settings → Secrets."
    )
    st.stop()

# ---------------- RECOMMEND MOVIES ----------------

if st.button(
    "🎬 SHOW MY HERO MOVIES",
    use_container_width=True
):
    try:
        with st.spinner("Searching movie records..."):

            person = search_person(api_key, hero)

            if not person:
                st.warning("Hero not found.")
                st.stop()

            movies = get_movies(
                api_key,
                person["id"],
                LANGUAGE_CODES[language]
            )

        if not movies:
            st.warning("No matching movie records found.")

        else:
            st.success(
                f"{len(movies)} possible main-cast records found!"
            )

            st.markdown("## 🎥 MOVIE COLLECTION")

            for movie in movies:
                title = movie.get("title", "Unknown Movie")
                year = movie.get("release_date", "")[:4]

                with st.expander(
                    f"🎬 {title} ({year})"
                ):

                    poster = movie.get("poster_path")

                    if poster:
                        st.image(
                            "https://image.tmdb.org/t/p/w500"
                            + poster,
                            width=190
                        )

                    st.write(
                        "**Release Date:**",
                        movie.get("release_date", "Not available")
                    )

                    st.write(
                        "**Credited Character:**",
                        movie.get("character") or "Not available"
                    )

                    try:
                        show_details(api_key, movie, hero)
                    except requests.exceptions.RequestException:
                        st.warning("Movie cast details unavailable.")

    except requests.exceptions.RequestException:
        st.error(
            "TMDB connection error. Check your internet connection."
        )

    except Exception as error:
        st.error(f"Something went wrong: {error}")

# ---------------- FOOTER ----------------

st.divider()

st.markdown(
    "<center>🎬 Created by LANKE PRADEEP| AI & ML Project</center>",
    unsafe_allow_html=True
)

st.caption("Movie information provided by TMDB.")
