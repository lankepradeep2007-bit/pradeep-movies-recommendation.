
import streamlit as st
import urllib.parse
import urllib.request
import json

# -----------------------------------
# PRADEEP MOVIES RECOMMENDATION
# -----------------------------------

st.set_page_config(
    page_title="Pradeep Movies Recommendation",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 PRADEEP MOVIES RECOMMENDATION")
st.subheader("Discover movies of your favourite heroes!")

st.write(
    "Choose your language and favourite hero "
    "to explore their movies."
)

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


def tmdb_request(endpoint, params=None):
    """Send a request to TMDB."""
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

    try:
        with urllib.request.urlopen(request, timeout=25) as response:
            return json.loads(response.read().decode("utf-8"))
    except Exception as error:
        st.error("TMDB connection error: " + str(error))
        return None


@st.cache_data(ttl=86400)
def find_hero(hero_name):
    data = tmdb_request(
        "search/person",
        {"query": hero_name}
    )

    if data and data.get("results"):
        return data["results"][0]["id"]

    return None


@st.cache_data(ttl=86400)
def get_hero_movies(person_id):
    data = tmdb_request(
        f"person/{person_id}/movie_credits"
    )

    if data:
        return data.get("cast", [])

    return []


@st.cache_data(ttl=86400)
def get_movie_cast(movie_id):
    data = tmdb_request(
        f"movie/{movie_id}/credits"
    )

    if data:
        return data.get("cast", [])

    return []


# -----------------------------------
# USER SELECTION
# -----------------------------------

language = st.selectbox(
    "🌐 Select Language",
    ["Telugu", "Hindi"]
)

hero = st.selectbox(
    "⭐ Select Your Favourite Hero",
    HEROES[language]
)

if st.button("🎬 Recommend Movies", use_container_width=True):

    with st.spinner("Finding movies... Please wait"):

        person_id = find_hero(hero)

        if not person_id:
            st.warning("Hero information not found in TMDB.")
        else:
            movies = get_hero_movies(person_id)

            language_code = LANGUAGE_CODES[language]

            # Only original Telugu or Hindi movies
            filtered_movies = [
                movie for movie in movies
                if movie.get("original_language") == language_code
                and movie.get("release_date")
                and movie.get("character")
            ]

            # Remove duplicate movie records
            unique_movies = {}
            for movie in filtered_movies:
                unique_movies[movie["id"]] = movie

            filtered_movies = list(unique_movies.values())

            filtered_movies.sort(
                key=lambda movie: movie.get("release_date", ""),
                reverse=True
            )

            if not filtered_movies:
                st.info(
                    "No matching original-language movies "
                    "were found for this hero."
                )

            else:
                st.success(
                    f"Found {len(filtered_movies)} movies "
                    f"for {hero}!"
                )

                for movie in filtered_movies:

                    title = movie.get(
                        "title", "Unknown Movie"
                    )

                    year = movie.get(
                        "release_date", "Unknown"
                    )[:4]

                    poster_path = movie.get("poster_path")

                    with st.expander(
                        f"🎬 {title} ({year})"
                    ):

                        if poster_path:
                            st.image(
                                "https://image.tmdb.org/t/p/w500"
                                + poster_path,
                                width=180
                            )

                        st.write("**Movie:**", title)
                        st.write("**Release Year:**", year)
                        st.write(
                            "**Hero:**",
                            hero,
                            "-",
                            movie.get("character", "Not available")
                        )

                        if st.button(
                            "Show Cast Details",
                            key=f"cast_{movie['id']}"
                        ):
                            with st.spinner("Loading cast..."):
                                cast = get_movie_cast(movie["id"])

                            if cast:
                                st.write("### Cast and Character Names")

                                female_cast = [
                                    person for person in cast
                                    if person.get("gender") == 1
                                ]

                                if female_cast:
                                    st.write("**Female cast:**")
                                    for person in female_cast[:5]:
                                        st.write(
                                            "- ",
                                            person.get("name", "Unknown"),
                                            " — ",
                                            person.get("character", "Not available")
                                        )
                                else:
                                    st.write(
                                        "**Female cast:** Not available"
                                    )

                                st.write("**Other cast members:**")
                                for person in cast[:12]:
                                    if person.get("gender") != 1:
                                        st.write(
                                            "- ",
                                            person.get("name", "Unknown"),
                                            " — ",
                                            person.get("character", "Not available")
                                        )

                                st.caption(
                                    "TMDB does not reliably identify "
                                    "which cast member is the villain. "
                                    "Check the movie credits for that role."
                                )
                            else:
                                st.info("Cast details not available.")

st.divider()

st.caption(
    "Created by Pradeep | AI & ML Project 🎬"
)

st.caption(
    "Movie information provided by TMDB. "
    "This product uses the TMDB API but is not endorsed or certified by TMDB."
)
