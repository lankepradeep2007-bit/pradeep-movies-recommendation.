
import streamlit as st
import requests

st.set_page_config(
    page_title="Pradeep Movies Recommendation",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬LANKE PRADEEP MOVIES RECOMMENDATION")
st.subheader("Only Main Hero Movies")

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

LANGUAGES = {
    "Telugu": "te",
    "Hindi": "hi"
}

# Manually verified role data can be added here.
VERIFIED_ROLES = {}


def get_key():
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
        {"api_key": api_key, "query": hero}
    )
    people = data.get("results", [])
    return people[0] if people else None


@st.cache_data(ttl=3600)
def get_hero_movies(api_key, person_id, language):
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

        # Exclude voice-only roles
        if movie.get("character") and (
            "voice" in movie["character"].lower()
        ):
            continue

        # Keep only records marked as main cast.
        # TMDB billing order is not proof of a main-hero role.
        if movie.get("order", 999) > 2:
            continue

        movies[movie["id"]] = movie

    return sorted(
        movies.values(),
        key=lambda m: m.get("release_date", ""),
        reverse=True
    )


@st.cache_data(ttl=3600)
def get_details(api_key, movie_id):
    return api_get(
        f"movie/{movie_id}",
        {
            "api_key": api_key,
            "append_to_response": "credits"
        }
    )


def show_details(api_key, movie, hero):
    details = get_details(api_key, movie["id"])
    cast = details.get("credits", {}).get("cast", [])

    roles = VERIFIED_ROLES.get(movie["id"], {})

    st.markdown("### ⭐ Main Hero")
    st.write("**Actor:**", hero)
    st.write(
        "**Character:**",
        movie.get("character") or "Not available"
    )

    st.markdown("### 🌸 Heroine")
    heroine = roles.get("heroine")

    if heroine:
        st.write("**Actress:**", heroine[0])
        st.write("**Character:**", heroine[1])
    else:
        st.info("Heroine role not verified.")

    st.markdown("### 🦹 Villain")
    villain = roles.get("villain")

    if villain:
        st.write("**Actor:**", villain[0])
        st.write("**Character:**", villain[1])
    else:
        st.info("Villain role not verified.")

    st.markdown("### 🎭 Movie Cast")
    for person in cast[:15]:
        st.write(
            f"• {person.get('name', 'Unknown')} — "
            f"{person.get('character') or 'Not available'}"
        )


api_key = get_key()

if not api_key:
    st.error("TMDB_API_KEY is missing in Streamlit Secrets.")
    st.stop()

language = st.selectbox(
    "🌐 Select Language",
    ["Telugu", "Hindi"]
)

hero = st.selectbox(
    "⭐ Select Favourite Hero",
    HEROES[language]
)

if st.button("🎬 Recommend Movies", use_container_width=True):

    try:
        with st.spinner("Searching main cast movie records..."):

            person = search_person(api_key, hero)

            if not person:
                st.warning("Hero not found.")
                st.stop()

            movies = get_hero_movies(
                api_key,
                person["id"],
                LANGUAGES[language]
            )

        if not movies:
            st.warning("No matching movie records found.")

        else:
            st.success(
                f"{len(movies)} possible main-cast movie records found."
            )

            for movie in movies:
                title = movie.get("title", "Unknown")
                year = movie.get("release_date", "")[:4]

                with st.expander(f"🎬 {title} ({year})"):

                    if movie.get("poster_path"):
                        st.image(
                            "https://image.tmdb.org/t/p/w500"
                            + movie["poster_path"],
                            width=180
                        )

                    st.write(
                        "**Release year:**",
                        year or "Not available"
                    )

                    st.write(
                        "**Credited character:**",
                        movie.get("character") or "Not available"
                    )

                    try:
                        show_details(api_key, movie, hero)
                    except requests.exceptions.RequestException:
                        st.warning("Movie cast details unavailable.")

    except requests.exceptions.RequestException:
        st.error("TMDB connection error. Check your internet.")
    except Exception as error:
        st.error(f"Error: {error}")


st.divider()
st.caption("Created by LANKE PRADEEP | AI & ML Project 🎬")
st.caption("Movie information provided by TMDB.")
