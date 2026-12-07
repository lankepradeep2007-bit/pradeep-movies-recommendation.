
import streamlit as st
import requests

st.set_page_config(
    page_title="Pradeep Movies Recommendation",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 PRADEEP MOVIES RECOMMENDATION")
st.subheader("Discover movies of your favourite heroes!")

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

LANGUAGES = {"Telugu": "te", "Hindi": "hi"}

# Add verified roles using TMDB movie ID as the key.
# Example:
# VERIFIED_ROLES = {
#   12345: {
#       "heroine": ("Actress", "Character"),
#       "villain": ("Actor", "Character")
#   }
# }
VERIFIED_ROLES = {}


def api_get(url, params):
    response = requests.get(url, params=params, timeout=25)
    response.raise_for_status()
    return response.json()


def get_key():
    try:
        return st.secrets["TMDB_API_KEY"]
    except Exception:
        return None


@st.cache_data(ttl=3600)
def find_person(api_key, name):
    data = api_get(
        "https://api.themoviedb.org/3/search/person",
        {"api_key": api_key, "query": name}
    )
    results = data.get("results", [])
    return results[0] if results else None


@st.cache_data(ttl=3600)
def find_movies(api_key, person_id, language):
    data = api_get(
        f"https://api.themoviedb.org/3/person/{person_id}/movie_credits",
        {"api_key": api_key}
    )

    movies = [
        m for m in data.get("cast", [])
        if m.get("original_language") == language
        and m.get("release_date")
    ]

    movies.sort(
        key=lambda m: m.get("release_date", ""),
        reverse=True
    )
    return movies


@st.cache_data(ttl=3600)
def movie_info(api_key, movie_id):
    return api_get(
        f"https://api.themoviedb.org/3/movie/{movie_id}",
        {
            "api_key": api_key,
            "append_to_response": "credits"
        }
    )


def display_details(api_key, movie, hero):
    info = movie_info(api_key, movie["id"])
    cast = info.get("credits", {}).get("cast", [])

    st.markdown("### ⭐ Hero")
    st.write("**Actor:**", hero)
    st.write(
        "**Character:**",
        movie.get("character") or "Not available"
    )

    roles = VERIFIED_ROLES.get(movie["id"], {})

    st.markdown("### 🌸 Heroine")
    if roles.get("heroine"):
        actress, character = roles["heroine"]
        st.write("**Actress:**", actress)
        st.write("**Character:**", character)
    else:
        st.info("Heroine role not verified.")
        female_cast = [p for p in cast if p.get("gender") == 1]
        for person in female_cast[:5]:
            st.write(
                f"• {person.get('name')} — "
                f"{person.get('character') or 'Character unavailable'}"
            )

    st.markdown("### 🦹 Villain")
    if roles.get("villain"):
        actor, character = roles["villain"]
        st.write("**Actor:**", actor)
        st.write("**Character:**", character)
    else:
        st.info("Villain role not verified.")

    st.markdown("### 🎭 Other Cast")
    for person in cast[:15]:
        st.write(
            f"• {person.get('name', 'Unknown')} — "
            f"{person.get('character') or 'Character unavailable'}"
        )


api_key = get_key()

if not api_key:
    st.error("TMDB API key missing. Add it in Streamlit Secrets.")
    st.stop()

language = st.selectbox(
    "🌐 Select Language",
    list(HEROES.keys())
)

hero = st.selectbox(
    "⭐ Select Favourite Hero",
    HEROES[language]
)

if st.button("🎬 Recommend Movies", use_container_width=True):
    try:
        with st.spinner("Searching movies..."):
            person = find_person(api_key, hero)

            if not person:
                st.warning("Hero not found.")
                st.stop()

            movies = find_movies(
                api_key,
                person["id"],
                LANGUAGES[language]
            )

        if not movies:
            st.warning("No matching movies found.")
        else:
            st.success(f"Found {len(movies)} movie records!")
            st.markdown("## 🎥 Movie Collection")

            for movie in movies:
                title = movie.get("title", "Unknown")
                year = movie.get("release_date", "")[:4]

                with st.expander(f"🎬 {title} ({year})"):
                    poster = movie.get("poster_path")
                    if poster:
                        st.image(
                            "https://image.tmdb.org/t/p/w500" + poster,
                            width=180
                        )

                    st.write(
                        "**Release date:**",
                        movie.get("release_date", "Not available")
                    )
                    st.write(
                        "**Overview:**",
                        movie.get("overview") or "Not available"
                    )

                    try:
                        display_details(api_key, movie, hero)
                    except requests.exceptions.RequestException:
                        st.warning("Cast details could not be loaded.")

    except requests.exceptions.RequestException:
        st.error("Connection problem. Check your internet and API key.")
    except Exception as error:
        st.error(f"Error: {error}")


st.divider()
st.caption("Created by Pradeep | AI & ML Project 🎬")
st.caption("Movie data provided by TMDB.")
