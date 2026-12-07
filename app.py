
import streamlit as st
import requests
import os
import html

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="LANKE PRADEEP MOVIES",
    page_icon="🎬",
    layout="wide"
)

# =========================================================
# TMDB API
# Add TMDB_API_KEY in Streamlit Secrets
# =========================================================

API_KEY = st.secrets.get("TMDB_API_KEY", os.getenv("TMDB_API_KEY", ""))
BASE_URL = "https://api.themoviedb.org/3"
IMAGE_URL = "https://image.tmdb.org/t/p/"

if not API_KEY:
    st.error("TMDB API key not found. Add TMDB_API_KEY in Streamlit Secrets.")
    st.stop()


def tmdb_get(endpoint, params=None):
    params = params or {}
    params["api_key"] = API_KEY

    try:
        response = requests.get(
            BASE_URL + endpoint,
            params=params,
            timeout=20
        )
        response.raise_for_status()
        return response.json()
    except requests.RequestException:
        return {}


# =========================================================
# SESSION STATE
# =========================================================

defaults = {
    "selected_movie": None,
    "selected_person": None,
    "person_movies": [],
    "person_type": None,
    "active_page": "HOME",
    "selected_hero": None,
    "selected_category": None
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# =========================================================
# CINEMATIC DESIGN
# =========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;500;600;700;800&family=Poppins:wght@300;400;500;600;700&display=swap');

.stApp {
    background:
    radial-gradient(circle at top, #292013 0%, #100e0b 40%, #050505 100%);
    color: #f5ead2;
    font-family: 'Poppins', sans-serif;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 1.5rem;
    max-width: 1200px;
}

.main-title {
    text-align: center;
    font-family: 'Cinzel', serif;
    font-size: clamp(30px, 6vw, 58px);
    font-weight: 800;
    letter-spacing: 3px;
    color: #e6c77b;
    text-shadow: 0 0 25px rgba(218,175,83,0.3);
    margin-bottom: 5px;
}

.top-line {
    width: 150px;
    height: 2px;
    background: linear-gradient(90deg, transparent, #d7b45c, transparent);
    margin: 15px auto;
}

.tagline {
    text-align: center;
    color: #c7b17b;
    letter-spacing: 5px;
    font-size: 12px;
    margin-bottom: 8px;
}

.language-line {
    text-align: center;
    color: #a99568;
    letter-spacing: 3px;
    font-size: 11px;
    margin-bottom: 25px;
}

.section-title {
    color: #e5c477;
    font-family: 'Cinzel', serif;
    font-size: 27px;
    text-align: center;
    letter-spacing: 2px;
    margin: 20px 0;
}

.gold-text {
    color: #e5c477;
}

div.stButton > button {
    background: linear-gradient(135deg, #d9b76b, #947035);
    color: #100d08;
    border: 1px solid #e7ca83;
    border-radius: 9px;
    font-weight: 700;
    min-height: 43px;
    transition: 0.2s;
}

div.stButton > button:hover {
    background: linear-gradient(135deg, #f4dda0, #bd9650);
    color: #080705;
    border-color: #f4dda0;
}

div[data-testid="stRadio"] label {
    color: #e8d6ad;
}

div[data-testid="stSelectbox"] label,
div[data-testid="stTextInput"] label {
    color: #d9bd7c;
}

div[data-testid="stSelectbox"] > div > div {
    background: #17130d;
    border: 1px solid #8f713a;
    color: #f5ead2;
}

.movie-card {
    background: linear-gradient(145deg, #211b11, #100e0a);
    border: 1px solid #71582d;
    border-radius: 12px;
    padding: 15px;
    margin: 8px 0;
}

.movie-name {
    color: #f0d18a;
    font-size: 17px;
    font-weight: 600;
}

.movie-meta {
    color: #b9a77d;
    font-size: 12px;
    margin-top: 5px;
}

.person-card {
    background: linear-gradient(145deg, #251e12, #100e0a);
    border: 1px solid #8e713d;
    border-radius: 12px;
    padding: 15px;
    text-align: center;
    color: #e8c879;
    font-family: 'Cinzel', serif;
    font-weight: 600;
    margin-bottom: 8px;
}

.detail-box {
    background: #17130d;
    border: 1px solid #806538;
    border-radius: 12px;
    padding: 18px;
    margin-top: 15px;
}

.footer {
    text-align: center;
    color: #9e895b;
    border-top: 1px solid #4d3b20;
    padding-top: 20px;
    margin-top: 50px;
    font-size: 12px;
}

div[data-testid="stAlert"] {
    background: #211b11;
}
</style>
""", unsafe_allow_html=True)


# =========================================================
# HEADER
# =========================================================

st.markdown("""
<div style="text-align:center;">
    <div class="tagline">THE ULTIMATE CINEMA EXPERIENCE</div>
    <div class="main-title">LANKE PRADEEP MOVIES</div>
    <div class="top-line"></div>
    <div class="tagline">DISCOVER • EXPLORE • ENJOY</div>
    <div class="language-line">TELUGU CINEMA | HINDI CINEMA</div>
</div>
""", unsafe_allow_html=True)


# =========================================================
# LANGUAGE
# =========================================================

language_choice = st.radio(
    "SELECT CINEMA LANGUAGE",
    ["Telugu", "Hindi"],
    horizontal=True,
    key="language_choice"
)

LANGUAGE_CODE = "te" if language_choice == "Telugu" else "hi"

if st.session_state.get("previous_language") != language_choice:
    st.session_state.selected_movie = None
    st.session_state.selected_person = None
    st.session_state.person_movies = []
    st.session_state.selected_hero = None
    st.session_state.selected_category = None
    st.session_state.previous_language = language_choice


# =========================================================
# HERO LISTS
# =========================================================

TELUGU_HEROES = [
    "Prabhas", "Allu Arjun", "Jr NTR", "Ram Charan",
    "Mahesh Babu", "Pawan Kalyan", "Chiranjeevi", "Nani",
    "Vijay Deverakonda", "Ravi Teja", "Nagarjuna",
    "Venkatesh", "Ram Pothineni", "Naga Chaitanya",
    "Balakrishna", "Sumanth", "Tarun", "Manchu Manoj",
    "Manchu Vishnu", "Gopichand", "Nithiin", "Sharwanand",
    "Nikhil Siddhartha", "Adivi Sesh", "Varun Tej",
    "Sai Dharam Tej", "Vaisshnav Tej",
    "Bellamkonda Sreenivas", "Sudheer Babu", "Kalyan Ram"
]

HINDI_HEROES = [
    "Shah Rukh Khan", "Salman Khan", "Aamir Khan",
    "Hrithik Roshan", "Akshay Kumar", "Ranbir Kapoor",
    "Ranveer Singh", "Ajay Devgn", "Varun Dhawan",
    "Tiger Shroff", "Kartik Aaryan", "Shahid Kapoor",
    "Saif Ali Khan", "Sanjay Dutt"
]


# =========================================================
# DIRECTOR NAMES BY LANGUAGE
# =========================================================

TELUGU_DIRECTORS = [
    "S. S. Rajamouli",
    "Trivikram Srinivas",
    "Sukumar",
    "Koratala Siva",
    "Boyapati Srinu",
    "Puri Jagannadh",
    "Anil Ravipudi",
    "V. V. Vinayak",
    "Krish Jagarlamudi",
    "Sekhar Kammula",
    "Gautham Vasudev Menon",
    "Harish Shankar",
    "Srikanth Odela",
    "Prashanth Neel",
    "Nag Ashwin",
    "Vamsi Paidipally",
    "Sandeep Reddy Vanga",
    "Maruthi",
    "Chandoo Mondeti",
    "Sailesh Kolanu",
    "Deva Katta",
    "Hanu Raghavapudi",
    "Venky Atluri",
    "Bobby Kolli",
    "Meher Ramesh",
    "Surender Reddy",
    "K. S. Ravindra",
    "Sujeeth",
    "Tharun Bhascker",
    "Vivek Athreya"
]

HINDI_DIRECTORS = [
    "Sanjay Leela Bhansali",
    "Rajkumar Hirani",
    "Rohit Shetty",
    "Karan Johar",
    "Aditya Chopra",
    "Anurag Kashyap",
    "Zoya Akhtar",
    "Farah Khan",
    "Kabir Khan",
    "Siddharth Anand",
    "Imtiaz Ali",
    "Sooraj Barjatya",
    "Ashutosh Gowariker",
    "Vishal Bhardwaj",
    "Madhur Bhandarkar",
    "Ayan Mukerji",
    "Shoojit Sircar",
    "Sriram Raghavan",
    "Luv Ranjan",
    "Vikramaditya Motwane",
    "Abhishek Pathak",
    "Ali Abbas Zafar",
    "Vikas Bahl",
    "Raj Mehta",
    "Ramesh Sippy",
    "David Dhawan",
    "Anand L. Rai",
    "Nitesh Tiwari",
    "Meghna Gulzar",
    "Sandeep Reddy Vanga"
]


# =========================================================
# HEROINE NAMES BY LANGUAGE
# =========================================================

TELUGU_HEROINES = [
    "Anushka Shetty",
    "Samantha Ruth Prabhu",
    "Rashmika Mandanna",
    "Sai Pallavi",
    "Pooja Hegde",
    "Kajal Aggarwal",
    "Tamannaah Bhatia",
    "Shruti Haasan",
    "Keerthy Suresh",
    "Nivetha Thomas",
    "Rakul Preet Singh",
    "Ritu Varma",
    "Krithi Shetty",
    "Sreeleela",
    "Mrunal Thakur",
    "Raashi Khanna",
    "Catherine Tresa",
    "Mehreen Pirzada",
    "Lavanya Tripathi",
    "Regina Cassandra",
    "Nabha Natesh",
    "Anjali",
    "Eesha Rebba",
    "Faria Abdullah",
    "Nidhhi Agerwal",
    "Payal Rajput",
    "Priya Bhavani Shankar",
    "Aishwarya Rajesh",
    "Amala Akkineni",
    "Soundarya"
]

HINDI_HEROINES = [
    "Deepika Padukone",
    "Alia Bhatt",
    "Katrina Kaif",
    "Kareena Kapoor",
    "Priyanka Chopra",
    "Anushka Sharma",
    "Shraddha Kapoor",
    "Kiara Advani",
    "Kriti Sanon",
    "Kangana Ranaut",
    "Vidya Balan",
    "Taapsee Pannu",
    "Janhvi Kapoor",
    "Sara Ali Khan",
    "Madhuri Dixit",
    "Aishwarya Rai Bachchan",
    "Rani Mukerji",
    "Kajol",
    "Disha Patani",
    "Triptii Dimri",
    "Yami Gautam",
    "Bhumi Pednekar",
    "Parineeti Chopra",
    "Sonakshi Sinha",
    "Rashmika Mandanna",
    "Mrunal Thakur",
    "Tamannaah Bhatia",
    "Shilpa Shetty",
    "Sridevi",
    "Juhi Chawla"
]


# =========================================================
# PERSON SEARCH AND MOVIE CREDITS
# =========================================================

def search_person(name):
    data = tmdb_get(
        "/search/person",
        {
            "query": name,
            "language": "en-US",
            "include_adult": "false"
        }
    )
    results = data.get("results", [])

    if not results:
        return None

    # Prefer an exact name match
    exact = [
        p for p in results
        if p.get("name", "").lower() == name.lower()
    ]

    return exact[0] if exact else results[0]


def get_person_movies(person_id, person_type):
    data = tmdb_get(
        f"/person/{person_id}/movie_credits",
        {"language": "en-US"}
    )

    if person_type == "Director":
        credits = [
            m for m in data.get("crew", [])
            if m.get("job") == "Director"
        ]
    elif person_type == "Heroine":
        credits = [
            m for m in data.get("cast", [])
            if m.get("order", 999) <= 5
        ]
    else:
        credits = [
            m for m in data.get("cast", [])
            if m.get("order", 999) <= 2
        ]

    movies = []
    seen = set()

    for movie in credits:
        movie_id = movie.get("id")
        if not movie_id or movie_id in seen:
            continue

        # Only show movies of the selected language
        if movie.get("original_language") != LANGUAGE_CODE:
            continue

        title = movie.get("title") or movie.get("original_title") or ""

        if not title:
            continue

        seen.add(movie_id)
        movies.append(movie)

    movies.sort(
        key=lambda m: m.get("release_date") or "",
        reverse=True
    )

    return movies


# =========================================================
# MOVIE DETAILS
# =========================================================

def show_movie_details(movie_id):
    data = tmdb_get(
        f"/movie/{movie_id}",
        {
            "language": "en-US",
            "append_to_response": "credits"
        }
    )

    if not data or not data.get("id"):
        st.error("Movie details could not be loaded.")
        return

    credits = data.get("credits", {})
    cast = credits.get("cast", [])
    crew = credits.get("crew", [])

    title = data.get("title") or data.get("original_title") or "Movie"

    st.markdown('<div class="detail-box">', unsafe_allow_html=True)

    st.markdown(
        f'<h2 class="gold-text">{html.escape(title)}</h2>',
        unsafe_allow_html=True
    )

    poster = data.get("poster_path")
    backdrop = data.get("backdrop_path")

    image_path = backdrop or poster

    if image_path:
        st.image(IMAGE_URL + "w780" + image_path, use_container_width=True)
    else:
        st.info("Poster is not available for this movie.")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.write("**Release Date**")
        st.write(data.get("release_date") or "Not available")

    with col2:
        st.write("**Rating**")
        st.write(str(data.get("vote_average", "Not available")) + " / 10")

    with col3:
        st.write("**Runtime**")
        runtime = data.get("runtime")
        st.write(f"{runtime} minutes" if runtime else "Not available")

    genres = ", ".join(
        g.get("name", "") for g in data.get("genres", [])
    )
    st.write("**Genres:**", genres or "Not available")

    countries = ", ".join(
        c.get("name", "") for c in data.get("production_countries", [])
    )
    st.write("**Country:**", countries or "Not available")

    overview = data.get("overview") or "Story details are not available."
    st.write("**Story:**")
    st.write(overview)

    director_names = [
        p.get("name", "")
        for p in crew
        if p.get("job") == "Director"
    ]

    st.write("**Director:**", ", ".join(director_names) or "Not available")

    heroine_names = [
        p.get("name", "")
        for p in cast
        if p.get("gender") == 1 and p.get("order", 999) <= 5
    ]

    st.write("**Heroines / Lead actresses:**",
             ", ".join(heroine_names) or "Not available")

    main_cast = [
        p.get("name", "")
        for p in cast[:8]
        if p.get("name")
    ]

    st.write("**Main Cast:**",
             ", ".join(main_cast) or "Not available")

    st.markdown('</div>', unsafe_allow_html=True)


# =========================================================
# MOVIE LIST
# =========================================================

def show_movies(movies):
    if not movies:
        st.warning(
            "No matching movies found for this language. "
            "Try another name."
        )
        return

    for movie in movies:
        movie_id = movie.get("id")
        title = movie.get("title") or movie.get("original_title") or "Movie"
        date = movie.get("release_date") or "Year unavailable"
        year = date[:4] if len(date) >= 4 else "Year unavailable"
        rating = movie.get("vote_average")

        if rating is None:
            rating_text = "Not rated"
        else:
            rating_text = f"{rating:.1f}/10"

        with st.container():
            st.markdown(
                f"""
                <div class="movie-card">
                    <div class="movie-name">{html.escape(title)}</div>
                    <div class="movie-meta">
                        YEAR: {html.escape(year)}
                        &nbsp; | &nbsp;
                        RATING: {rating_text}
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

            if st.button(
                "VIEW DETAILS",
                key=f"movie_{movie_id}",
                use_container_width=True
            ):
                st.session_state.selected_movie = movie_id

            if st.session_state.selected_movie == movie_id:
                show_movie_details(movie_id)


# =========================================================
# PERSON SECTION
# =========================================================

def person_section(person_type, names):
    st.markdown(
        f'<div class="section-title">{person_type.upper()}S</div>',
        unsafe_allow_html=True
    )

    st.caption(f"{language_choice} cinema")

    selected_name = st.selectbox(
        f"SELECT {person_type.upper()}",
        ["Choose a name"] + names,
        key=f"choose_{person_type}_{language_choice}"
    )

    if st.button(
        f"EXPLORE {person_type.upper()} MOVIES",
        key=f"explore_{person_type}_{language_choice}",
        use_container_width=True
    ):
        if selected_name == "Choose a name":
            st.warning(f"Please select a {person_type.lower()} name.")
        else:
            with st.spinner(f"Finding {selected_name}'s movies..."):
                person = search_person(selected_name)

                if not person:
                    st.session_state.person_movies = []
                    st.session_state.selected_person = selected_name
                    st.warning("Person not found in TMDB.")
                else:
                    movies = get_person_movies(
                        person["id"],
                        person_type
                    )

                    st.session_state.person_movies = movies
                    st.session_state.selected_person = selected_name
                    st.session_state.person_type = person_type
                    st.session_state.selected_movie = None

    if (
        st.session_state.selected_person
        and st.session_state.person_type == person_type
    ):
        st.markdown(
            f'<div class="section-title">{html.escape(st.session_state.selected_person)} MOVIES</div>',
            unsafe_allow_html=True
        )

        show_movies(st.session_state.person_movies)


# =========================================================
# HERO MOVIES
# =========================================================

def get_hero_movies(hero_name):
    person = search_person(hero_name)

    if not person:
        return []

    data = tmdb_get(
        f"/person/{person['id']}/movie_credits",
        {"language": "en-US"}
    )

    movies = []
    seen = set()

    for movie in data.get("cast", []):
        movie_id = movie.get("id")

        if not movie_id or movie_id in seen:
            continue

        if movie.get("original_language") != LANGUAGE_CODE:
            continue

        if movie.get("order", 999) > 2:
            continue

        seen.add(movie_id)
        movies.append(movie)

    movies.sort(
        key=lambda m: m.get("release_date") or "",
        reverse=True
    )

    return movies


# =========================================================
# CATEGORIES
# =========================================================

GENRES = {
    "Action": 28,
    "Adventure": 12,
    "Animation": 16,
    "Comedy": 35,
    "Crime": 80,
    "Drama": 18,
    "Family": 10751,
    "Fantasy": 14,
    "Horror": 27,
    "Mystery": 9648,
    "Romance": 10749,
    "Science Fiction": 878,
    "Thriller": 53
}


def get_category_movies(genre_id):
    data = tmdb_get(
        "/discover/movie",
        {
            "with_genres": genre_id,
            "with_original_language": LANGUAGE_CODE,
            "sort_by": "popularity.desc",
            "page": 1,
            "language": "en-US"
        }
    )
    return data.get("results", [])


# =========================================================
# NAVIGATION
# =========================================================

pages = [
    "🏠 HOME",
    "🎭 HEROES",
    "🎬 CATEGORIES",
    "🎥 DIRECTORS",
    "🌟 HEROINES"
]

page_labels = {
    "🏠 HOME": "HOME",
    "🎭 HEROES": "HEROES",
    "🎬 CATEGORIES": "CATEGORIES",
    "🎥 DIRECTORS": "DIRECTORS",
    "🌟 HEROINES": "HEROINES"
}

selected_page = st.radio(
    "NAVIGATION",
    pages,
    horizontal=True,
    label_visibility="collapsed"
)

# =========================================================
# HOME
# =========================================================

if selected_page == "🏠 HOME":
    st.markdown(
        '<div class="section-title">✦ WELCOME TO YOUR CINEMA ✦</div>',
        unsafe_allow_html=True
    )


# =========================================================
# HEROES
# =========================================================

elif selected_page == "🎭 HEROES":
    st.markdown(
        '<div class="section-title">🎭 HEROES</div>',
        unsafe_allow_html=True
    )

    hero_names = (
        TELUGU_HEROES
        if language_choice == "Telugu"
        else HINDI_HEROES
    )

    selected_hero = st.selectbox(
        "SELECT YOUR HERO",
        ["Choose a hero"] + hero_names,
        key=f"hero_select_{language_choice}"
    )

    if st.button(
        "EXPLORE HERO MOVIES",
        use_container_width=True
    ):
        if selected_hero == "Choose a hero":
            st.warning("Please select a hero.")
        else:
            with st.spinner("Loading hero movies..."):
                st.session_state.selected_hero = selected_hero
                st.session_state.person_movies = get_hero_movies(selected_hero)
                st.session_state.person_type = "Hero"
                st.session_state.selected_person = selected_hero
                st.session_state.selected_movie = None

    if (
        st.session_state.selected_hero
        and st.session_state.person_type == "Hero"
    ):
        st.markdown(
            f'<div class="section-title">{html.escape(st.session_state.selected_hero)} MOVIES</div>',
            unsafe_allow_html=True
        )
        show_movies(st.session_state.person_movies)


# =========================================================
# CATEGORIES
# =========================================================

elif selected_page == "🎬 CATEGORIES":
    st.markdown(
        '<div class="section-title">🎬 MOVIE CATEGORIES</div>',
        unsafe_allow_html=True
    )

    category = st.selectbox(
        "SELECT MOVIE CATEGORY",
        list(GENRES.keys()),
        key=f"category_{language_choice}"
    )

    if st.button("EXPLORE CATEGORY", use_container_width=True):
        with st.spinner("Loading movies..."):
            st.session_state.person_movies = get_category_movies(
                GENRES[category]
            )
            st.session_state.selected_person = category
            st.session_state.person_type = "Category"
            st.session_state.selected_movie = None

    if st.session_state.person_type == "Category":
        st.markdown(
            f'<div class="section-title">{html.escape(st.session_state.selected_person)} MOVIES</div>',
            unsafe_allow_html=True
        )
        show_movies(st.session_state.person_movies)


# =========================================================
# DIRECTORS
# =========================================================

elif selected_page == "🎥 DIRECTORS":
    director_names = (
        TELUGU_DIRECTORS
        if language_choice == "Telugu"
        else HINDI_DIRECTORS
    )

    person_section("Director", director_names)


# =========================================================
# HEROINES
# =========================================================

elif selected_page == "🌟 HEROINES":
    heroine_names = (
        TELUGU_HEROINES
        if language_choice == "Telugu"
        else HINDI_HEROINES
    )

    person_section("Heroine", heroine_names)


# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<div class="footer">
    LANKE PRADEEP MOVIES<br>
    TELUGU CINEMA | HINDI CINEMA<br><br>
    Created by LANKE PRADEEP | AI & ML Project
</div>
""", unsafe_allow_html=True)
