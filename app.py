
import streamlit as st
import urllib.parse
import urllib.request
import json

st.set_page_config(
    page_title="Pradeep Movies Recommendation",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 PRADEEP MOVIES RECOMMENDATION")
st.subheader("Discover movies of your favourite heroes!")

st.write("Choose your language and favourite hero.")

HEROES = {
    "Telugu": [
        "Prabhas", "Allu Arjun", "Jr NTR",
        "Ram Charan", "Mahesh Babu", "Pawan Kalyan",
        "Chiranjeevi", "Nani", "Vijay Deverakonda",
        "Ravi Teja", "Nagarjuna", "Venkatesh",
        "Ram Pothineni", "Naga Chaitanya", "Balakrishna"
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

# Add verified role information here when available.
# Format:
# movie_id: {
#     "heroine": ("Actress Name", "Character Name"),
#     "villain": ("Actor Name", "Character Name")
# }
VERIFIED_ROLES = {}


def tmdb_request(endpoint, params=None):
    try:
        api_key = st.secrets["TMDB_API_KEY"]

        query = {"api_key": api_key}
        if params:
            query.update(params)

        url = (
            "https://api.themoviedb.org/3/"
            + endpoint
            + "?"
            + urllib.parse.urlencode(query)
        )

        request = urllib.request.Request(
            url,
            headers={"User-Agent": "PradeepMoviesRecommendation/1.0"}
        )

        with urllib.request.urlopen(request, timeout=25) as response:
            return json.loads(response.read().decode("utf-8"))

    except Exception as error:
        st.error("TMDB connection error: " + str(error))
        return None


@st.cache_data(ttl=86400)
def find_hero(name):
    data = tmdb_request(
        "search/person",
        {"query": name}
    )

    if data and data.get("results"):
        return data["results"][0]["id"]

    return None


@st.cache_data(ttl=86400)
def get_movies(person_id):
    data = tmdb_request(
        f"person/{person_id}/movie_credits"
    )

    return data.get("cast", []) if data else []


@st.cache_data(ttl=86400)
def get_cast(movie_id):
    data = tmdb_request(
        f"movie/{movie_id}/credits"
    )

    return data.get("cast", []) if data else []


language = st.selectbox(
    "🌐 Select Language",
    ["Telugu", "Hindi"]
)

hero = st.selectbox(
    "⭐ Select Your Favourite Hero",
    HEROES[language]
)

if st.button("🎬 Recommend Movies", use_container_width=True):

    with st.spinner("Finding your movies..."):

        person_id = find_hero(hero)

        if not person_id:
            st.warning("Hero not found.")
        else:
            movies = get_movies(person_id)

            movies = [
                movie for movie in movies
                if movie.get("original_language")
                == LANGUAGE_CODES[language]
                and movie.get("release_date")
                and movie.get("character")
            ]

            unique_movies = {
                movie["id"]: movie for movie in movies
            }

            movies = list(unique_movies.values())

            movies.sort(
                key=lambda x: x.get("release_date", ""),
                reverse=True
            )

            st.success(f"Found {len(movies)} matching movies!")

            for movie in movies:

                movie_id = movie["id"]
                title = movie.get("title", "Unknown")
                year = movie.get("release_date", "")[:4]

                with st.expander(f"🎬 {title} ({year})"):

                    poster = movie.get("poster_path")

                    if poster:
                        st.image(
                            "https://image.tmdb.org/t/p/w500"
                            + poster,
                            width=180
                        )

                    st.write(f"**Movie:** {title}")
                    st.write(f"**Release Year:** {year}")
                    st.write(
                        f"**Hero:** {hero} — "
                        f"{movie.get('character', 'Not available')}"
                    )

                    cast = get_cast(movie_id)
                    cast.sort(key=lambda x: x.get("order", 999))

                    verified = VERIFIED_ROLES.get(movie_id, {})

                    st.write("### 👩 Heroine")

                    if "heroine" in verified:
                        name, character = verified["heroine"]
                        st.write(f"**{name}** — {character}")
                    else:
                        female_cast = [
                            person for person in cast
                            if person.get("gender") == 1
                        ]

                        if female_cast:
                            candidate = female_cast[0]
                            st.write(
                                f"**{candidate.get('name')}** — "
                                f"{candidate.get('character') or 'Not available'}"
                            )
                            st.caption(
                                "First-billed female cast member; "
                                "heroine role is not confirmed."
                            )
                        else:
                            st.write("Not available")

                    st.write("### 🦹 Villain")

                    if "villain" in verified:
                        name, character = verified["villain"]
                        st.write(f"**{name}** — {character}")
                    else:
                        st.write("Not available")
                        st.caption(
                            "Villain role has not been verified."
                        )

                    with st.expander("View Full Cast"):
                        if cast:
                            for person in cast[:20]:
                                st.write(
                                    f"- {person.get('name', 'Unknown')} — "
                                    f"{person.get('character') or 'Not available'}"
                                )
                        else:
                            st.write("Cast details not available.")

st.divider()

st.caption("Created by Pradeep | AI & ML Project 🎬")
st.caption(
    "This product uses the TMDB API but is not endorsed "
    "or certified by TMDB."
)
