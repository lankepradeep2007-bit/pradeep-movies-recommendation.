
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

LANGUAGES = {
    "Telugu": "te",
    "Hindi": "hi"
}

# Add verified heroine and villain details here.
# Use the TMDB movie ID as the dictionary key.
VERIFIED_ROLES = {}


def api_get(endpoint, params):
    url = "https://api.themoviedb.org/3/" + endpoint
    response = requests.get(url, params=params, timeout=25)
    response.raise_for_status()
    return response.json()


def get_api_key():
    try:
        return st.secrets["TMDB_API_KEY"]
    except Exception:
        return None


@st.cache_data(ttl=3600)
def search_hero(api_key, hero):
    data = api_get(
        "search/person",
        {"api_key": api_key, "query": hero}
    )

    people = data.get("results", [])
    return people[0] if people else None


@st.cache_data(ttl=3600)
def get_movies(api_key, person_id, language):
    data = api_get(
        f"person/{person_id}/movie_credits",
        {"api_key": api_key}
    )

    movies = {}

    for movie in data.get("cast", []):
        if (
            movie.get("original_language") == language
            and movie.get("release_date")
            and movie.get("title")
        ):
            movie_id = movie.get("id")
            if movie_id:
                movies[movie_id] = movie

    return sorted(
        movies.values(),
        key=lambda m: m.get("release_date", ""),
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


def show_movie_details(api_key, movie, hero):
    details = get_movie_details(api_key, movie["id"])
    cast = details.get("credits", {}).get("cast", [])

    st.markdown("### ⭐ Hero")
    st.write("**Actor:**", hero)
    st.write(
        "**Character:**",
        movie.get("character") or "Not available"
    )

    roles = VERIFIED_ROLES.get(movie["id"], {})

    st.markdown("### 🌸 Heroine")
    heroine = roles.get("heroine")

    if heroine:
        st.write("**Actress:**", heroine[0])
        st.write("**Character:**", heroine[1])
    else:
        st.info("Heroine role not verified.")
        for person in [
            p for p in cast if p.get("gender") == 1
        ][:5]:
            st.write(
                f"• {person.get('name')} — "
                f"{person.get('character') or 'Not available'}"
            )

    st.markdown("### 🦹 Villain")
    villain = roles.get("villain")

    if villain:
        st.write("**Actor:**", villain[0])
        st.write("**Character:**", villain[1])
    else:
        st.info("Villain role not verified.")

    st.markdown("### 🎭 Other Cast Members")
    for person in cast[:15]:
        st.write(
            f"• {person.get('name', 'Unknown')} — "
            f"{person.get('character') or 'Not available'}"
        )


api_key = get_api_key()

if not api_key:
    st.error(
        "TMDB API key missing. Add TMDB_API_KEY "
        "in Streamlit Settings → Secrets."
    )
    st.stop()

language_name = st.selectbox(
    "🌐 Select Language",
    ["Telugu", "Hindi"]
)

hero = st.selectbox(
    "⭐ Select Your Favourite Hero",
    HEROES[language_name]
)

if st.button("🎬 Recommend Movies", use_container_width=True):
    try:
        with st.spinner("Finding movies..."):
            person = search_hero(api_key, hero)

            if not person:
                st.warning("Hero not found.")
                st.stop()

            movies = get_movies(
                api_key,
                person["id"],
                LANGUAGES[language_name]
            )

        if not movies:
            st.warning("No matching movies found.")
        else:
            st.success(
                f"Found {len(movies)} available movie records!"
            )

            st.markdown("## 🎥 Movie Collection")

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
                        "**Release date:**",
                        movie.get("release_date")
                    )

                    st.write(
                        "**Hero's credited role:**",
                        movie.get("character") or "Not available"
                    )

                    try:
                        show_movie_details(api_key, movie, hero)
                    except requests.exceptions.RequestException:
                        st.warning("Could not load cast details.")

    except requests.exceptions.RequestException:
        st.error(
            "Connection error. Check your internet connection "
            "and TMDB API key."
        )
    except Exception as error:
        st.error(f"Error: {error}")


st.divider()
st.caption("Created by Pradeep | AI & ML Project 🎬")
st.caption("Movie data provided by TMDB.")
