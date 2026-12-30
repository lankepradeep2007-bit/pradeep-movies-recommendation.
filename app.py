
import streamlit as st
import requests
import os
import html
import re
import json
import uuid
import hmac
import io
import zipfile
import stat
from pathlib import PurePosixPath
from supabase import create_client

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="LANKE PRADEEP MOVIES | Telugu & Hindi Movie Recommendations",
    page_icon="🎬",
    layout="wide"
)

# =====================================================
# GOOGLE ANALYTICS
# =====================================================

st.html(
    """
    <script>
    (function () {
        if (window.lpAnalyticsInstalled) return;
        window.lpAnalyticsInstalled = true;

        window.dataLayer = window.dataLayer || [];

        function gtag() {
            window.dataLayer.push(arguments);
        }

        window.gtag = gtag;
        gtag('js', new Date());
        gtag('config', 'G-CXBBM6DPC1');

        var script = document.createElement('script');
        script.async = true;
        script.src =
            'https://www.googletagmanager.com/gtag/js?id=G-CXBBM6DPC1';

        document.head.appendChild(script);
    })();
    </script>
    """,
    unsafe_allow_javascript=True
)
# =====================================================
# TMDB API
# =====================================================

try:
    API_KEY = st.secrets["TMDB_API_KEY"]
except Exception:
    API_KEY = os.getenv("TMDB_API_KEY", "")

BASE_URL = "https://api.themoviedb.org/3"
IMAGE_URL = "https://image.tmdb.org/t/p/"

if not API_KEY:
    st.error("TMDB API key is missing. Add TMDB_API_KEY in Streamlit Secrets.")
    st.stop()

# =====================================================
# SUPABASE CONNECTION
# =====================================================

try:
    SUPABASE_URL = st.secrets["SUPABASE_URL"]
    SUPABASE_SECRET_KEY = st.secrets["SUPABASE_SECRET_KEY"]
    ADMIN_PASSWORD = st.secrets["ADMIN_PASSWORD"]

    supabase = create_client(SUPABASE_URL, SUPABASE_SECRET_KEY)

except Exception:
    st.error("Supabase settings are missing or incorrect. Check Streamlit Secrets.")
    st.stop()

SONGS_BUCKET = "movie-songs"
SONGS_MANIFEST = "songs-library.json"

MAX_SONG_SIZE = 50 * 1024 * 1024
MAX_ZIP_SIZE = 200 * 1024 * 1024
MAX_TOTAL_SONG_SIZE = 200 * 1024 * 1024
MAX_SONGS_PER_ZIP = 100

# =====================================================
# HERO LISTS
# =====================================================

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

HERO_ALIASES = {
    "Jr NTR": ["N. T. Rama Rao Jr.", "NTR", "Jr. NTR"],
    "Naga Chaitanya": ["Naga Chaitanya Akkineni"],
    "Nagarjuna": ["Akkineni Nagarjuna", "Nagarjuna Akkineni"],
    "Balakrishna": ["Nandamuri Balakrishna", "NBK"],
    "Venkatesh": ["Venkatesh Daggubati"],
    "Kalyan Ram": ["Nandamuri Kalyan Ram", "Nandamuri Kalyanram"],
    "Sai Dharam Tej": ["Sai Durgha Tej"],
    "Vaisshnav Tej": ["Panja Vaisshnav Tej"],
    "Bellamkonda Sreenivas": ["Bellamkonda Sai Sreenivas"]
}

KNOWN_HERO_IDS = {
    "Jr NTR": 148037,
    "Naga Chaitanya": 237052,
    "Nagarjuna": 149958,
    "Balakrishna": 150529,
    "Kalyan Ram": 1065421
}

# =====================================================
# DIRECTORS BY LANGUAGE
# =====================================================

TELUGU_DIRECTORS = [
    "S. S. Rajamouli", "Trivikram Srinivas", "Sukumar",
    "Koratala Siva", "Boyapati Srinu", "Puri Jagannadh",
    "Anil Ravipudi", "V. V. Vinayak", "Krish Jagarlamudi",
    "Sekhar Kammula", "Gautham Vasudev Menon", "Harish Shankar",
    "Srikanth Odela", "Prashanth Neel", "Nag Ashwin",
    "Vamsi Paidipally", "Sandeep Reddy Vanga", "Maruthi",
    "Chandoo Mondeti", "Sailesh Kolanu", "Deva Katta",
    "Hanu Raghavapudi", "Venky Atluri", "Bobby Kolli",
    "Meher Ramesh", "Surender Reddy", "K. S. Ravindra",
    "Sujeeth", "Tharun Bhascker", "Vivek Athreya"
]

HINDI_DIRECTORS = [
    "Sanjay Leela Bhansali", "Rajkumar Hirani", "Rohit Shetty",
    "Karan Johar", "Aditya Chopra", "Anurag Kashyap",
    "Zoya Akhtar", "Farah Khan", "Kabir Khan",
    "Siddharth Anand", "Imtiaz Ali", "Sooraj Barjatya",
    "Ashutosh Gowariker", "Vishal Bhardwaj", "Madhur Bhandarkar",
    "Ayan Mukerji", "Shoojit Sircar", "Sriram Raghavan",
    "Luv Ranjan", "Vikramaditya Motwane", "Abhishek Pathak",
    "Ali Abbas Zafar", "Vikas Bahl", "Raj Mehta",
    "Ramesh Sippy", "David Dhawan", "Anand L. Rai",
    "Nitesh Tiwari", "Meghna Gulzar", "Sandeep Reddy Vanga"
]

DIRECTOR_ALIASES = {
    "S. S. Rajamouli": ["SS Rajamouli", "S S Rajamouli"],
    "Trivikram Srinivas": ["Trivikram"],
    "V. V. Vinayak": ["VV Vinayak"],
    "K. S. Ravindra": ["Bobby Kolli", "K S Ravindra"],
    "Gautham Vasudev Menon": ["Gautham Menon"],
    "Sandeep Reddy Vanga": ["Sandeep Reddy"],
    "Tharun Bhascker": ["Tharun Bhascker Dhaassyam"],
    "Sanjay Leela Bhansali": ["SLB"],
    "Ayan Mukerji": ["Ayan Mukherjee"],
    "Anand L. Rai": ["Aanand L Rai"]
}

# =====================================================
# HEROINES BY LANGUAGE
# =====================================================

TELUGU_HEROINES = [
    "Anushka Shetty", "Samantha Ruth Prabhu",
    "Rashmika Mandanna", "Sai Pallavi", "Pooja Hegde",
    "Kajal Aggarwal", "Tamannaah Bhatia", "Shruti Haasan",
    "Keerthy Suresh", "Nivetha Thomas", "Rakul Preet Singh",
    "Ritu Varma", "Krithi Shetty", "Sreeleela",
    "Mrunal Thakur", "Raashi Khanna", "Catherine Tresa",
    "Mehreen Pirzada", "Lavanya Tripathi", "Regina Cassandra",
    "Nabha Natesh", "Anjali", "Eesha Rebba", "Faria Abdullah",
    "Nidhhi Agerwal", "Payal Rajput", "Priya Bhavani Shankar",
    "Aishwarya Rajesh", "Amala Akkineni", "Soundarya",
    "Anupama Parameswaran", "Bhagyashri Borse"
]

HINDI_HEROINES = [
    "Deepika Padukone", "Alia Bhatt", "Katrina Kaif",
    "Kareena Kapoor", "Priyanka Chopra", "Anushka Sharma",
    "Shraddha Kapoor", "Kiara Advani", "Kriti Sanon",
    "Kangana Ranaut", "Vidya Balan", "Taapsee Pannu",
    "Janhvi Kapoor", "Sara Ali Khan", "Madhuri Dixit",
    "Aishwarya Rai Bachchan", "Rani Mukerji", "Kajol",
    "Disha Patani", "Triptii Dimri", "Yami Gautam",
    "Bhumi Pednekar", "Parineeti Chopra", "Sonakshi Sinha",
    "Rashmika Mandanna", "Mrunal Thakur", "Tamannaah Bhatia",
    "Shilpa Shetty", "Sridevi", "Juhi Chawla"
]

HEROINE_ALIASES = {
    "Samantha Ruth Prabhu": ["Samantha"],
    "Tamannaah Bhatia": ["Tamannaah"],
    "Kajal Aggarwal": ["Kajal Agarwal"],
    "Rashmika Mandanna": ["Rashmika"],
    "Sai Pallavi": ["Sai Pallavi Senthamarai"],
    "Anushka Shetty": ["Sweety Shetty"],
    "Nidhhi Agerwal": ["Nidhhi Agarwal"],
    "Janhvi Kapoor": ["Jhanvi Kapoor"],
    "Triptii Dimri": ["Tripti Dimri"],
    "Aishwarya Rai Bachchan": ["Aishwarya Rai"],
    "Kareena Kapoor": ["Kareena Kapoor Khan"],
    "Priyanka Chopra": ["Priyanka Chopra Jonas"],
    "Anupama Parameswaran": ["Anupama Parameshwaran"],
    "Bhagyashri Borse": ["Bhagyasri Borse"]
}

VILLAIN_OVERRIDES = {}

# =====================================================
# NANDAMURI KALYAN RAM FILMOGRAPHY
# =====================================================

KALYAN_RAM_FILMS = [
    ("Tholi Choopulone", 2003, []),
    ("Abhimanyu", 2003, []),
    ("Athanokkade", 2005, []),
    ("Asadhyudu", 2006, []),
    ("Lakshmi Kalyanam", 2007, []),
    ("Vijayadasami", 2007, []),
    ("Hare Ram", 2008, []),
    ("Jayeebhava", 2009, []),
    ("Kalyan Ram Kathi", 2010, []),
    ("Om 3D", 2013, []),
    ("Pataas", 2015, []),
    ("Sher", 2015, []),
    ("Ism", 2016, []),
    ("MLA", 2018, ["Manchi Lakshanalunna Abbayi"]),
    ("Naa Nuvve", 2018, []),
    ("118", 2019, []),
    ("Entha Manchivaadavuraa", 2020, []),
    ("Bimbisara", 2022, []),
    ("Amigos", 2023, []),
    ("Devil", 2023, ["The British Secret Agent"]),
    ("Arjun S/O Vyjayanthi", 2025, [
        "Arjun Son Of Vyjayanthi",
        "Arjun Son of Vyjayanthi"
    ])
]

# =====================================================
# SESSION STATE
# =====================================================

defaults = {
    "selected_movie": None,
    "selected_language": "Telugu",
    "selected_hero": None,
    "selected_category": None,
    "active_director": None,
    "active_heroine": None,
    "songs_admin": False,
    "selected_song_movie": None,
    "selected_song_id": None
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# =====================================================
# ORIGINAL BLACK AND GOLD DESIGN
# =====================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;500;600;700;800&family=Poppins:wght@300;400;500;600;700&display=swap');

html, body, [data-testid="stAppViewContainer"] {
    background:
        radial-gradient(circle at top left, #252019 0%, transparent 35%),
        radial-gradient(circle at bottom right, #17130c 0%, transparent 40%),
        #080808 !important;
    color: #f5e8c8;
    font-family: 'Poppins', sans-serif;
}

[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
    max-width: 1200px;
}

.luxury-header {
    text-align: center;
    padding: 35px 12px 30px;
    border: 1px solid #80652f;
    border-radius: 16px;
    background: linear-gradient(135deg, #17130d, #090909, #21190d);
    box-shadow: 0 0 25px rgba(194,153,67,0.12);
    margin-bottom: 25px;
}

.luxury-header h1 {
    font-family: 'Cinzel', serif;
    color: #e8c77b;
    font-size: clamp(27px, 5vw, 48px);
    font-weight: 800;
    letter-spacing: 3px;
    margin: 15px 0;
}

.luxury-header p {
    color: #d6c29a;
    letter-spacing: 4px;
    font-size: 12px;
}

.gold-line {
    height: 2px;
    width: 100px;
    background: linear-gradient(90deg, transparent, #d7ad55, transparent);
    margin: 15px auto;
}

.welcome-title {
    text-align: center;
    color: #e8c77b;
    font-family: 'Cinzel', serif;
    font-size: clamp(22px, 4vw, 34px);
    letter-spacing: 2px;
    margin: 30px 0;
}

.section-title {
    color: #e8c77b;
    font-family: 'Cinzel', serif;
    font-size: 24px;
    text-align: center;
    margin: 25px 0;
}

.movie-card {
    background: linear-gradient(145deg, #1c1913, #0d0d0d);
    border: 1px solid #80652f;
    border-radius: 12px;
    padding: 18px;
    margin: 12px 0;
}

.movie-title {
    color: #f2d58d;
    font-size: 17px;
    font-weight: 600;
}

.movie-info {
    color: #b9aa8b;
    font-size: 13px;
    margin-top: 7px;
}

.detail-heading {
    color: #e8c77b;
    font-family: 'Cinzel', serif;
    border-bottom: 1px solid #80652f;
    padding-bottom: 8px;
    margin-top: 25px;
}

div.stButton > button {
    background: linear-gradient(135deg, #d9b45f, #9c742c);
    color: #100d08;
    border: 1px solid #e8c77b;
    border-radius: 8px;
    font-weight: 700;
    letter-spacing: 1px;
    min-height: 42px;
}

div.stButton > button:hover {
    background: #f0d28b;
    color: #080808;
    border-color: #fff0bd;
}

.stSelectbox label,
.stRadio label {
    color: #e8c77b !important;
}

.luxury-footer {
    text-align: center;
    padding: 30px 10px;
    margin-top: 45px;
    border-top: 1px solid #80652f;
    color: #bca979;
}

.luxury-footer p {
    font-size: 12px;
    letter-spacing: 1px;
}

div[data-testid="stRadio"] > div {
    justify-content: center;
    gap: 12px;
}

div[data-testid="stRadio"] label {
    background: #17130d;
    border: 1px solid #80652f;
    padding: 8px 18px;
    border-radius: 8px;
}

@media(max-width: 600px) {
    .luxury-header {
        padding: 25px 8px;
    }
    .luxury-header p {
        letter-spacing: 2px;
    }
    .block-container {
        padding-left: 12px;
        padding-right: 12px;
    }
}
</style>
""", unsafe_allow_html=True)

# =====================================================
# TMDB REQUEST
# =====================================================

@st.cache_data(ttl=3600, show_spinner=False)
def tmdb_get(endpoint, params=None):

    request_params = {
        "api_key": API_KEY,
        "language": "en-US"
    }

    if params:
        request_params.update(params)

    try:
        response = requests.get(
            BASE_URL + endpoint,
            params=request_params,
            timeout=20
        )

        if response.status_code == 200:
            return response.json()

        return {}

    except requests.RequestException:
        return {}

# =====================================================
# NAME NORMALIZATION
# =====================================================

def normalize_name(name):
    return re.sub(r"[^a-z0-9]", "", str(name).lower())

# =====================================================
# ENGLISH MOVIE TITLE
# =====================================================

@st.cache_data(ttl=86400, show_spinner=False)
def get_english_title(movie_id):

    details = tmdb_get(f"/movie/{movie_id}")
    title = details.get("title", "")

    def is_non_english_script(value):
        return any(
            "\u0C00" <= char <= "\u0C7F" or
            "\u0900" <= char <= "\u097F"
            for char in value
        )

    if title and not is_non_english_script(title):
        return title

    alternatives = tmdb_get(
        f"/movie/{movie_id}/alternative_titles"
    )

    for item in alternatives.get("titles", []):

        if item.get("iso_3166_1") in ["US", "GB", "IN"]:
            alternative = item.get("title", "")

            if alternative and not is_non_english_script(alternative):
                return alternative

    return "English title unavailable"

# =====================================================
# PERSON SEARCH
# =====================================================

@st.cache_data(ttl=86400, show_spinner=False)
def search_person_id(person_name, aliases_tuple=()):

    names_to_search = [person_name] + list(aliases_tuple)
    all_results = []

    for search_name in names_to_search:

        data = tmdb_get(
            "/search/person",
            {
                "query": search_name,
                "include_adult": False,
                "page": 1
            }
        )

        for person in data.get("results", []):
            if person.get("id"):
                all_results.append(person)

    if not all_results:
        return None

    unique = {
        person["id"]: person
        for person in all_results
    }

    target_names = {
        normalize_name(person_name)
    }

    target_names.update(
        normalize_name(alias)
        for alias in aliases_tuple
    )

    exact_matches = [
        person for person in unique.values()
        if normalize_name(person.get("name", "")) in target_names
    ]

    if not exact_matches:
        return None

    exact_matches.sort(
        key=lambda person: person.get("popularity", 0),
        reverse=True
    )

    return exact_matches[0].get("id")

# =====================================================
# FIND HERO
# =====================================================

@st.cache_data(ttl=86400, show_spinner=False)
def find_hero(hero_name):

    if hero_name in KNOWN_HERO_IDS:
        return KNOWN_HERO_IDS[hero_name]

    aliases = tuple(HERO_ALIASES.get(hero_name, []))

    return search_person_id(hero_name, aliases)

# =====================================================
# MAIN HERO CREDIT FILTER
# =====================================================

EXCLUDED_ROLE_WORDS = [
    "cameo", "guest", "special appearance",
    "special cameo", "narrator", "voice",
    "himself", "herself", "self", "uncredited",
    "archive footage", "presenter", "host"
]

def is_excluded_hero_role(movie):

    character = (movie.get("character") or "").lower()

    return any(
        word in character
        for word in EXCLUDED_ROLE_WORDS
    )


def is_main_hero_credit(movie, max_order=3):

    if is_excluded_hero_role(movie):
        return False

    try:
        cast_order = int(movie.get("order", 999))
    except (ValueError, TypeError):
        return False

    return cast_order <= max_order

# =====================================================
# HERO MOVIES
# =====================================================

@st.cache_data(ttl=3600, show_spinner=False)
def get_hero_movies(hero_name, language):

    language_code = "te" if language == "Telugu" else "hi"

    person_id = find_hero(hero_name)

    if not person_id:
        return []

    credits = tmdb_get(
        f"/person/{person_id}/movie_credits"
    )

    filtered = []
    seen = set()

    for movie in credits.get("cast", []):

        movie_id = movie.get("id")

        if not movie_id or movie_id in seen:
            continue

        if movie.get("original_language") != language_code:
            continue

        if not is_main_hero_credit(movie, max_order=3):
            continue

        title = (
            movie.get("title")
            or movie.get("original_title")
            or ""
        )

        normalized_title = normalize_name(title)

        if hero_name == "Prabhas" and normalized_title == "kannappa":
            continue

        seen.add(movie_id)
        movie["display_title"] = get_english_title(movie_id)
        filtered.append(movie)

    if hero_name == "Kalyan Ram" and language == "Telugu":

        verified_movies = []

        for movie in filtered:

            title_options = [
                normalize_name(movie.get("title", "")),
                normalize_name(movie.get("original_title", ""))
            ]

            matched = False

            for film_title, film_year, aliases in KALYAN_RAM_FILMS:

                accepted = [
                    normalize_name(film_title)
                ] + [
                    normalize_name(alias)
                    for alias in aliases
                ]

                if any(
                    option == accepted_title
                    for option in title_options
                    for accepted_title in accepted
                    if option
                ):
                    release_date = movie.get("release_date", "")

                    if release_date:
                        try:
                            movie_year = int(release_date[:4])
                        except (ValueError, TypeError):
                            continue

                        if abs(movie_year - film_year) > 1:
                            continue

                    matched = True
                    break

            if matched:
                verified_movies.append(movie)

        filtered = verified_movies

    filtered.sort(
        key=lambda movie: movie.get("release_date") or "",
        reverse=True
    )

    return filtered

# =====================================================
# CATEGORIES
# =====================================================

CATEGORY_IDS = {
    "Action": 28,
    "Comedy": 35,
    "Drama": 18,
    "Romance": 10749,
    "Thriller": 53,
    "Horror": 27,
    "Adventure": 12,
    "Fantasy": 14,
    "Science Fiction": 878,
    "Family": 10751
}

@st.cache_data(ttl=3600, show_spinner=False)
def get_category_movies(category, language):

    language_code = "te" if language == "Telugu" else "hi"

    data = tmdb_get(
        "/discover/movie",
        {
            "with_genres": CATEGORY_IDS[category],
            "with_original_language": language_code,
            "sort_by": "popularity.desc",
            "include_adult": False,
            "page": 1
        }
    )

    movies = data.get("results", [])

    for movie in movies:
        movie["display_title"] = get_english_title(movie["id"])

    return movies

# =====================================================
# DIRECTOR / HEROINE MOVIES
# =====================================================

@st.cache_data(ttl=3600, show_spinner=False)
def get_person_movies(person_id, language, person_type):

    credits = tmdb_get(
        f"/person/{person_id}/movie_credits"
    )

    language_code = "te" if language == "Telugu" else "hi"
    movies = []

    if person_type == "Director":

        for movie in credits.get("crew", []):

            if movie.get("job", "").lower() != "director":
                continue

            if movie.get("original_language") != language_code:
                continue

            movies.append(movie)

    else:

        for movie in credits.get("cast", []):

            if movie.get("original_language") != language_code:
                continue

            try:
                order = int(movie.get("order", 999))
            except (ValueError, TypeError):
                order = 999

            if order > 10:
                continue

            movies.append(movie)

    unique = {
        movie["id"]: movie
        for movie in movies
        if movie.get("id")
    }

    result = list(unique.values())

    for movie in result:
        movie["display_title"] = get_english_title(movie["id"])

    result.sort(
        key=lambda x: x.get("release_date") or "",
        reverse=True
    )

    return result

# =====================================================
# MOVIE DETAILS
# =====================================================

def show_movie_details(movie_id):

    details = tmdb_get(
        f"/movie/{movie_id}",
        {"append_to_response": "credits"}
    )

    if not details:
        st.warning("Movie details could not be loaded.")
        return

    title = get_english_title(movie_id)

    if title == "English title unavailable":
        title = details.get("title") or "Title unavailable"

    overview = details.get("overview") or "Story information unavailable."
    poster = details.get("poster_path")
    backdrop = details.get("backdrop_path")

    release_date = details.get("release_date") or "Unknown"
    year = release_date[:4] if release_date != "Unknown" else "Unknown"

    rating = details.get("vote_average")

    rating_text = (
        f"{rating:.1f}/10"
        if isinstance(rating, (int, float))
        else "Not available"
    )

    runtime = details.get("runtime")
    runtime_text = f"{runtime} minutes" if runtime else "Not available"

    genres = ", ".join(
        g.get("name", "")
        for g in details.get("genres", [])
    ) or "Not available"

    countries = ", ".join(
        c.get("name", "")
        for c in details.get("production_countries", [])
    ) or "Not available"

    st.markdown("---")

    st.markdown(
        f"<h2 class='section-title'>{html.escape(title)}</h2>",
        unsafe_allow_html=True
    )

    if backdrop:
        st.image(
            IMAGE_URL + "w1280" + backdrop,
            use_container_width=True
        )

    col1, col2 = st.columns([1, 2])

    with col1:

        if poster:
            st.image(
                IMAGE_URL + "w500" + poster,
                use_container_width=True
            )
        else:
            st.info("Poster unavailable.")

    with col2:

        st.markdown(f"### {html.escape(title)}")
        st.write("**Year:**", year)
        st.write("**Rating:** ⭐", rating_text)
        st.write("**Release date:**", release_date)
        st.write("**Runtime:**", runtime_text)
        st.write("**Genres:**", genres)
        st.write("**Country:**", countries)

    st.markdown(
        "<h3 class='detail-heading'>MOVIE STORY</h3>",
        unsafe_allow_html=True
    )

    st.write(overview)

    credits = details.get("credits", {})

    cast = sorted(
        credits.get("cast", []),
        key=lambda person: person.get("order", 999)
    )

    crew = credits.get("crew", [])

    directors = [
        p.get("name")
        for p in crew
        if p.get("job") == "Director"
    ]

    st.markdown(
        "<h3 class='detail-heading'>DIRECTOR</h3>",
        unsafe_allow_html=True
    )

    st.write(", ".join(directors) if directors else "Not available")

    heroines = [
        p for p in cast
        if p.get("gender") == 1
    ]

    st.markdown(
        "<h3 class='detail-heading'>HEROINE / LEAD ACTRESS</h3>",
        unsafe_allow_html=True
    )

    if heroines:

        for person in heroines[:5]:

            name = person.get("name", "Unknown")
            character = person.get("character") or "Character unavailable"
            profile = person.get("profile_path")

            image_col, info_col = st.columns([1, 2])

            with image_col:

                if profile:
                    st.image(
                        IMAGE_URL + "w500" + profile,
                        use_container_width=True
                    )
                else:
                    st.info("Heroine photo unavailable.")

            with info_col:

                st.markdown(f"### {html.escape(name)}")
                st.write("**Character:**", character)

            st.markdown("---")

    else:
        st.write("Heroine information not available.")

    st.markdown(
        "<h3 class='detail-heading'>MAIN CAST & CHARACTERS</h3>",
        unsafe_allow_html=True
    )

    if cast:

        for person in cast[:20]:

            name = person.get("name", "Unknown")
            character = person.get("character") or "Character unavailable"

            st.write(f"**{name}** — {character}")

    else:
        st.write("Cast information not available.")

    st.markdown(
        "<h3 class='detail-heading'>VILLAIN / ANTAGONIST</h3>",
        unsafe_allow_html=True
    )

    villain = VILLAIN_OVERRIDES.get(movie_id)

    if villain:
        st.write(villain)
    else:
        st.info(
            "TMDB does not reliably identify the villain. "
            "Check the supporting cast and character names above."
        )

    crew_jobs = [
        ("Music Director", ["Original Music Composer", "Music"]),
        ("Writer", ["Writer", "Screenplay", "Story"]),
        ("Producer", ["Producer"]),
        ("Cinematography", ["Director of Photography"])
    ]

    for heading, jobs in crew_jobs:

        names = [
            p.get("name")
            for p in crew
            if p.get("job") in jobs and p.get("name")
        ]

        if names:

            st.markdown(
                f"<h3 class='detail-heading'>{heading.upper()}</h3>",
                unsafe_allow_html=True
            )

            st.write(", ".join(dict.fromkeys(names)))

    st.markdown("---")

# =====================================================
# SHOW MOVIES
# =====================================================

def show_movies(movies, key_prefix):

    if not movies:
        st.warning(
            "No matching movies found in TMDB for this language. "
            "TMDB may not have complete movie records."
        )
        return

    st.markdown(
        f"<p style='text-align:center;color:#c9ad70;'>"
        f"{len(movies)} MOVIES FOUND</p>",
        unsafe_allow_html=True
    )

    for index, movie in enumerate(movies):

        movie_id = movie.get("id")

        if not movie_id:
            continue

        title = (
            movie.get("display_title")
            or movie.get("title")
            or "Unknown movie"
        )

        year = (
            movie.get("release_date", "")[:4]
            if movie.get("release_date")
            else "Year unavailable"
        )

        rating = movie.get("vote_average")

        rating_text = (
            f"{rating:.1f}/10"
            if isinstance(rating, (int, float))
            else "Not rated"
        )

        st.markdown(
            f"""
            <div class="movie-card">
                <div class="movie-title">{html.escape(title)}</div>
                <div class="movie-info">
                    YEAR: {html.escape(year)}
                    &nbsp; | &nbsp;
                    RATING: ⭐ {html.escape(rating_text)}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        if st.button(
            "VIEW DETAILS",
            key=f"{key_prefix}_{movie_id}_{index}",
            use_container_width=True
        ):

            if st.session_state.selected_movie == movie_id:
                st.session_state.selected_movie = None
            else:
                st.session_state.selected_movie = movie_id

            st.rerun()

        if st.session_state.selected_movie == movie_id:
            show_movie_details(movie_id)

# =====================================================
# SUPABASE SONG LIBRARY
# =====================================================

def load_songs():

    try:
        result = supabase.storage.from_(SONGS_BUCKET).download(
            SONGS_MANIFEST
        )

        songs = json.loads(result.decode("utf-8"))

        return songs if isinstance(songs, list) else []

    except Exception:
        return []


def save_songs(songs):

    supabase.storage.from_(SONGS_BUCKET).upload(
        SONGS_MANIFEST,
        json.dumps(songs, ensure_ascii=False).encode("utf-8"),
        file_options={
            "content-type": "application/json",
            "upsert": "true"
        }
    )


def safe_filename(name):

    name = re.sub(r"[^a-zA-Z0-9._-]", "_", name)

    return name[:100] or "song.mp3"


# =====================================================
# BULK TELUGU SONG ZIP UPLOAD
# =====================================================

def bulk_upload_telugu_zip(uploaded_zip, existing_songs):

    uploaded_paths = []
    new_songs = []
    errors = []

    if uploaded_zip.size > MAX_ZIP_SIZE:
        raise ValueError("ZIP file must be 200 MB or smaller.")

    try:
        zip_file = zipfile.ZipFile(
            io.BytesIO(uploaded_zip.getvalue()),
            "r"
        )
    except zipfile.BadZipFile:
        raise ValueError("This is not a valid ZIP file.")

    with zip_file:

        mp3_entries = []

        for info in zip_file.infolist():

            if info.is_dir():
                continue

            filename = info.filename

            # Reject unsafe archive paths.
            if "\\" in filename:
                errors.append(f"Unsafe file path skipped: {filename}")
                continue

            path = PurePosixPath(filename)

            if (
                path.is_absolute()
                or ".." in path.parts
                or len(path.parts) != 2
                or not path.parts[0]
                or not path.parts[1]
            ):
                errors.append(
                    f"Skipped: {filename}. Use MovieName/SongName.mp3 format."
                )
                continue

            if path.suffix.lower() != ".mp3":
                continue

            # Reject symbolic links.
            unix_mode = info.external_attr >> 16

            if stat.S_ISLNK(unix_mode):
                errors.append(f"Symbolic link skipped: {filename}")
                continue

            # Reject encrypted entries.
            if info.flag_bits & 0x1:
                errors.append(f"Encrypted file skipped: {filename}")
                continue

            if info.file_size > MAX_SONG_SIZE:
                errors.append(f"Song exceeds 50 MB: {filename}")
                continue

            mp3_entries.append((info, path))

        if not mp3_entries:
            raise ValueError(
                "No valid MP3 files found. "
                "Use folders like Pushpa/SongName.mp3 inside the ZIP."
            )

        if len(mp3_entries) > MAX_SONGS_PER_ZIP:
            raise ValueError(
                f"Maximum {MAX_SONGS_PER_ZIP} songs allowed in one ZIP."
            )

        total_size = sum(info.file_size for info, path in mp3_entries)

        if total_size > MAX_TOTAL_SONG_SIZE:
            raise ValueError(
                "Total MP3 size must not exceed 200 MB."
            )

        progress = st.progress(0)
        status = st.empty()

        try:

            for index, (info, path) in enumerate(mp3_entries):

                movie_name = path.parts[0].strip()
                original_song_name = PurePosixPath(path.name).stem.strip()

                if not movie_name or not original_song_name:
                    errors.append(f"Invalid movie or song name: {info.filename}")
                    continue

                audio_data = zip_file.read(info)

                if not audio_data:
                    errors.append(f"Empty MP3 skipped: {info.filename}")
                    continue

                movie_folder = safe_filename(movie_name)
                song_filename = safe_filename(path.name)

                unique_name = (
                    str(uuid.uuid4()) + "_" + song_filename
                )

                storage_path = (
                    f"Telugu/{movie_folder}/{unique_name}"
                )

                status.info(
                    f"Uploading {index + 1} of {len(mp3_entries)}: "
                    f"{movie_name} — {original_song_name}"
                )

                supabase.storage.from_(SONGS_BUCKET).upload(
                    storage_path,
                    audio_data,
                    file_options={
                        "content-type": "audio/mpeg",
                        "upsert": "false"
                    }
                )

                uploaded_paths.append(storage_path)

                public_url = (
                    supabase.storage
                    .from_(SONGS_BUCKET)
                    .get_public_url(storage_path)
                )

                new_songs.append({
                    "id": str(uuid.uuid4()),
                    "language": "Telugu",
                    "movie": movie_name,
                    "song": original_song_name,
                    "path": storage_path,
                    "url": public_url
                })

                progress.progress(
                    (index + 1) / len(mp3_entries)
                )

            if not new_songs:
                raise ValueError("No songs could be uploaded.")

            # Save the manifest once after uploading all MP3 files.
            save_songs(existing_songs + new_songs)

            status.success(
                f"Uploaded {len(new_songs)} Telugu songs successfully!"
            )

            return new_songs, errors

        except Exception:
            # Remove uploaded files if the manifest cannot be saved.
            if uploaded_paths:
                try:
                    supabase.storage.from_(SONGS_BUCKET).remove(
                        uploaded_paths
                    )
                except Exception:
                    pass

            raise


# =====================================================
# MOVIE SONGS PAGE
# =====================================================

def show_movie_songs(language):

    st.markdown(
        "<h2 class='section-title'>✦ MOVIE SONGS ✦</h2>",
        unsafe_allow_html=True
    )

    st.write(
        "Select a movie to explore its songs. Tap a song to play."
    )

    songs = load_songs()

    language_songs = [
        song for song in songs
        if song.get("language") == language
    ]

    # -------------------------------------------------
    # ADMIN UPLOAD / DELETE
    # -------------------------------------------------

    with st.expander("🔐 ADMIN UPLOAD / DELETE"):

        if not st.session_state.get("songs_admin", False):

            password = st.text_input(
                "Enter admin password",
                type="password",
                key="songs_admin_password"
            )

            if st.button(
                "ADMIN LOGIN",
                key="songs_admin_login"
            ):

                if hmac.compare_digest(password, ADMIN_PASSWORD):
                    st.session_state.songs_admin = True
                    st.success("Admin login successful!")
                    st.rerun()
                else:
                    st.error("Incorrect admin password.")

        else:

            st.success("Admin access enabled.")

            if st.button(
                "ADMIN LOGOUT",
                key="songs_admin_logout"
            ):
                st.session_state.songs_admin = False
                st.rerun()

            # -----------------------------------------
            # BULK ZIP UPLOAD - TELUGU ONLY
            # -----------------------------------------

            if language == "Telugu":

                st.markdown(
                    "<h3 class='detail-heading'>BULK TELUGU SONG UPLOAD</h3>",
                    unsafe_allow_html=True
                )

                st.write(
                    "Upload one ZIP file containing multiple movie folders "
                    "and MP3 songs."
                )

                st.caption(
                    "ZIP format: MovieName/SongName.mp3. "
                    "Maximum ZIP size: 200 MB. Maximum 100 songs."
                )

                uploaded_zip = st.file_uploader(
                    "Choose Telugu songs ZIP file",
                    type=["zip"],
                    key="telugu_bulk_zip_upload"
                )

                if st.button(
                    "UPLOAD ALL TELUGU SONGS",
                    use_container_width=True,
                    key="upload_all_telugu_songs"
                ):

                    if uploaded_zip is None:
                        st.warning("Please choose a ZIP file first.")

                    else:

                        try:

                            current_songs = load_songs()

                            new_songs, upload_errors = bulk_upload_telugu_zip(
                                uploaded_zip,
                                current_songs
                            )

                            st.success(
                                f"Successfully added {len(new_songs)} songs!"
                            )

                            if upload_errors:
                                with st.expander("Files skipped"):
                                    for error in upload_errors:
                                        st.warning(error)

                            st.rerun()

                        except Exception as e:
                            st.error(f"Bulk upload failed: {e}")

            # -----------------------------------------
            # INDIVIDUAL MP3 UPLOAD
            # -----------------------------------------

            st.markdown("### UPLOAD INDIVIDUAL MOVIE SONG")

            movie_name = st.text_input(
                "Movie name",
                key="song_movie_name"
            )

            song_name = st.text_input(
                "Song name",
                key="song_song_name"
            )

            uploaded_file = st.file_uploader(
                "Choose MP3 file",
                type=["mp3"],
                key="movie_song_upload"
            )

            if st.button(
                "UPLOAD SONG",
                use_container_width=True,
                key="upload_movie_song"
            ):

                if not movie_name.strip() or not song_name.strip():
                    st.warning("Enter both movie name and song name.")

                elif uploaded_file is None:
                    st.warning("Choose an MP3 file.")

                elif uploaded_file.size > MAX_SONG_SIZE:
                    st.error("File must be 50 MB or smaller.")

                else:

                    storage_path = None

                    try:

                        unique_name = (
                            str(uuid.uuid4()) + "_" +
                            safe_filename(uploaded_file.name)
                        )

                        movie_folder = safe_filename(movie_name.strip())

                        storage_path = (
                            f"{language}/{movie_folder}/{unique_name}"
                        )

                        supabase.storage.from_(SONGS_BUCKET).upload(
                            storage_path,
                            uploaded_file.getvalue(),
                            file_options={
                                "content-type": "audio/mpeg",
                                "upsert": "false"
                            }
                        )

                        public_url = (
                            supabase.storage
                            .from_(SONGS_BUCKET)
                            .get_public_url(storage_path)
                        )

                        songs.append({
                            "id": str(uuid.uuid4()),
                            "language": language,
                            "movie": movie_name.strip(),
                            "song": song_name.strip(),
                            "path": storage_path,
                            "url": public_url
                        })

                        save_songs(songs)

                        st.success("Song uploaded successfully!")
                        st.rerun()

                    except Exception as e:
                        st.error(f"Upload failed: {e}")

            # -----------------------------------------
            # DELETE SONGS
            # -----------------------------------------

            st.markdown(
                "<h3 class='detail-heading'>DELETE SONGS</h3>",
                unsafe_allow_html=True
            )

            songs = load_songs()

            language_songs = [
                song for song in songs
                if song.get("language") == language
            ]

            if language_songs:

                delete_options = {
                    f"{song.get('movie', 'Movie')} — {song.get('song', 'Song')}": song.get("id")
                    for song in language_songs
                }

                selected_delete = st.selectbox(
                    "Select song to delete",
                    list(delete_options.keys()),
                    key=f"delete_song_select_{language}"
                )

                if st.button(
                    "DELETE SELECTED SONG",
                    use_container_width=True,
                    key=f"delete_movie_song_{language}"
                ):

                    try:

                        song_id = delete_options[selected_delete]

                        song_to_delete = next(
                            song for song in songs
                            if song.get("id") == song_id
                        )

                        supabase.storage.from_(SONGS_BUCKET).remove([
                            song_to_delete["path"]
                        ])

                        songs = [
                            song for song in songs
                            if song.get("id") != song_id
                        ]

                        save_songs(songs)

                        st.success("Song deleted successfully.")
                        st.rerun()

                    except Exception as e:
                        st.error(f"Delete failed: {e}")

            else:
                st.info("No songs available to delete.")

    # -------------------------------------------------
    # NORMAL LISTENING AREA
    # -------------------------------------------------

    songs = load_songs()

    language_songs = [
        song for song in songs
        if song.get("language") == language
    ]

    st.markdown(
        "<h3 class='detail-heading'>SELECT A MOVIE</h3>",
        unsafe_allow_html=True
    )

    if not language_songs:
        st.info(
            f"No {language} movie songs uploaded yet."
        )
        return

    movie_names = sorted(
        {
            song.get("movie", "").strip()
            for song in language_songs
            if song.get("movie", "").strip()
        },
        key=str.casefold
    )

    if not movie_names:
        st.info("No movies are available yet.")
        return

    selected_movie_name = st.selectbox(
        "CHOOSE MOVIE",
        movie_names,
        key=f"song_movie_selector_{language}"
    )

    if st.session_state.selected_song_movie != selected_movie_name:
        st.session_state.selected_song_movie = selected_movie_name
        st.session_state.selected_song_id = None

    st.markdown(
        f"<h3 class='section-title'>{html.escape(selected_movie_name.upper())}</h3>",
        unsafe_allow_html=True
    )

    movie_songs = [
        song for song in language_songs
        if song.get("movie", "").strip().casefold()
        == selected_movie_name.casefold()
    ]

    if not movie_songs:
        st.info("No songs found for this movie.")
        return

    st.write(f"🎵 {len(movie_songs)} songs available")

    for index, song in enumerate(movie_songs):

        song_id = song.get("id")
        song_title = song.get("song", "Untitled Song")

        st.markdown(
            f"""
            <div class="movie-card">
                <div class="movie-title">
                    🎵 {html.escape(song_title)}
                </div>
                <div class="movie-info">
                    MOVIE: {html.escape(selected_movie_name)}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        if st.button(
            f"▶ PLAY SONG: {song_title}",
            key=f"play_song_{language}_{song_id}_{index}",
            use_container_width=True
        ):
            st.session_state.selected_song_id = song_id
            st.rerun()

    selected_song = next(
        (
            song for song in movie_songs
            if song.get("id") == st.session_state.selected_song_id
        ),
        None
    )

    if selected_song:

        st.markdown(
            "<h3 class='detail-heading'>NOW PLAYING</h3>",
            unsafe_allow_html=True
        )

        st.markdown(
            f"""
            <div class="movie-card">
                <div class="movie-title">
                    🎶 {html.escape(selected_song.get('song', 'Song'))}
                </div>
                <div class="movie-info">
                    {html.escape(selected_movie_name)}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        song_url = selected_song.get("url")

        if song_url:
            st.audio(
                song_url,
                format="audio/mp3"
            )
        else:
            st.error("Song audio URL is not available.")

# =====================================================
# HEADER
# =====================================================

st.html("""
<div class="luxury-header">
    <div style="color:#c5a65a;letter-spacing:3px;font-size:11px;">
        THE ULTIMATE CINEMA EXPERIENCE
    </div>

    <h1>LANKE PRADEEP MOVIES</h1>

    <div class="gold-line"></div>

    <p>DISCOVER • EXPLORE • ENJOY</p>

    <div style="color:#bca979;font-size:12px;">
        TELUGU CINEMA | HINDI CINEMA
    </div>
</div>
""")

# =====================================================
# LANGUAGE SELECTOR
# =====================================================

language = st.radio(
    "SELECT CINEMA LANGUAGE",
    ["Telugu", "Hindi"],
    horizontal=True,
    key="language_choice"
)

if language != st.session_state.selected_language:

    st.session_state.selected_language = language
    st.session_state.selected_movie = None
    st.session_state.selected_hero = None
    st.session_state.selected_category = None
    st.session_state.active_director = None
    st.session_state.active_heroine = None
    st.session_state.selected_song_movie = None
    st.session_state.selected_song_id = None

    st.rerun()

# =====================================================
# NAVIGATION
# =====================================================

navigation = st.radio(
    "NAVIGATION",
    [
        "🏠 HOME",
        "🎭 HEROES",
        "🎬 CATEGORIES",
        "🎥 DIRECTORS",
        "🌟 HEROINES",
        "🎵 MOVIE SONGS"
    ],
    horizontal=True,
    key="main_navigation"
)



# =====================================================
# HOME
# =====================================================

if navigation == "🏠 HOME":

    st.markdown(
        "<h2 class='welcome-title'>✦ WELCOME TO LANKE PRADEEP MOVIES ✦</h2>",
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="movie-card">

    <h2 style="color:#e8c77b;text-align:center;">
    LANKE PRADEEP MOVIES
    </h2>

    <p style="text-align:center;color:#d6c29a;">
    Discover • Explore • Enjoy
    </p>

    <h3 style="color:#e8c77b;">Telugu and Hindi Movie Recommendations</h3>

    <p>
    Welcome to LANKE PRADEEP MOVIES, a movie recommendation
    platform for exploring Telugu cinema and Hindi cinema.
    Discover movies featuring popular heroes, explore film
    categories, find directors and heroines, and enjoy a
    movie songs library.
    </p>

    <h3 style="color:#e8c77b;">Explore Our Features</h3>

    <p>🎭 Telugu and Hindi Hero Movies</p>
    <p>🎬 Action, Comedy, Romance, Thriller and more</p>
    <p>🎥 Explore Famous Movie Directors</p>
    <p>🌟 Discover Popular Heroines</p>
    <p>🎵 Explore Movie Songs</p>
    <p>⭐ View Movie Details, Cast, Characters and Ratings</p>

    <p style="text-align:center;color:#e8c77b;">
    Created by LANKE PRADEEP | AI & ML Project
    </p>

    </div>
    """, unsafe_allow_html=True)

# =====================================================
# HEROES
# =====================================================

elif navigation == "🎭 HEROES":

    st.markdown(
        "<h2 class='section-title'>✦ EXPLORE YOUR FAVOURITE HEROES ✦</h2>",
        unsafe_allow_html=True
    )

    heroes = (
        TELUGU_HEROES
        if language == "Telugu"
        else HINDI_HEROES
    )

    selected_hero = st.selectbox(
        "SELECT YOUR FAVOURITE HERO",
        heroes,
        key=f"hero_select_{language}"
    )

    if st.button(
        "EXPLORE HERO MOVIES",
        use_container_width=True
    ):

        st.session_state.selected_hero = selected_hero
        st.session_state.selected_movie = None

        st.rerun()

    if st.session_state.selected_hero:

        hero = st.session_state.selected_hero

        st.markdown(
            f"<h2 class='section-title'>{html.escape(hero.upper())}</h2>",
            unsafe_allow_html=True
        )

        with st.spinner("Finding hero movies..."):
            movies = get_hero_movies(hero, language)

        show_movies(movies, f"hero_{language}_{hero}")

# =====================================================
# CATEGORIES
# =====================================================

elif navigation == "🎬 CATEGORIES":

    st.markdown(
        "<h2 class='section-title'>✦ EXPLORE MOVIE CATEGORIES ✦</h2>",
        unsafe_allow_html=True
    )

    selected_category = st.selectbox(
        "SELECT MOVIE CATEGORY",
        list(CATEGORY_IDS.keys()),
        key=f"category_select_{language}"
    )

    if st.button(
        "EXPLORE CATEGORY",
        use_container_width=True
    ):

        st.session_state.selected_category = selected_category
        st.session_state.selected_movie = None

        st.rerun()

    if st.session_state.selected_category:

        category = st.session_state.selected_category

        st.markdown(
            f"<h2 class='section-title'>{html.escape(category.upper())} MOVIES</h2>",
            unsafe_allow_html=True
        )

        with st.spinner("Finding movies..."):
            movies = get_category_movies(category, language)

        show_movies(movies, f"category_{language}_{category}")

# =====================================================
# DIRECTORS
# =====================================================

elif navigation == "🎥 DIRECTORS":

    st.markdown(
        "<h2 class='section-title'>✦ EXPLORE DIRECTORS ✦</h2>",
        unsafe_allow_html=True
    )

    directors = (
        TELUGU_DIRECTORS
        if language == "Telugu"
        else HINDI_DIRECTORS
    )

    selected_director_name = st.selectbox(
        "SELECT DIRECTOR",
        directors,
        key=f"director_select_{language}"
    )

    if st.button(
        "EXPLORE DIRECTOR MOVIES",
        use_container_width=True
    ):

        st.session_state.active_director = selected_director_name
        st.session_state.selected_movie = None

        st.rerun()

    if st.session_state.active_director:

        director_name = st.session_state.active_director

        st.markdown(
            f"<h2 class='section-title'>{html.escape(director_name.upper())}</h2>",
            unsafe_allow_html=True
        )

        aliases = tuple(
            DIRECTOR_ALIASES.get(director_name, [])
        )

        with st.spinner("Finding director movies..."):

            director_id = search_person_id(
                director_name,
                aliases
            )

            if director_id:
                movies = get_person_movies(
                    director_id,
                    language,
                    "Director"
                )
            else:
                movies = []

        show_movies(
            movies,
            f"director_{normalize_name(director_name)}_{language}"
        )

# =====================================================
# HEROINES
# =====================================================

elif navigation == "🌟 HEROINES":

    st.markdown(
        "<h2 class='section-title'>✦ EXPLORE HEROINES ✦</h2>",
        unsafe_allow_html=True
    )

    heroines = (
        TELUGU_HEROINES
        if language == "Telugu"
        else HINDI_HEROINES
    )

    selected_heroine_name = st.selectbox(
        "SELECT HEROINE",
        heroines,
        key=f"heroine_select_{language}"
    )

    if st.button(
        "EXPLORE HEROINE MOVIES",
        use_container_width=True
    ):

        st.session_state.active_heroine = selected_heroine_name
        st.session_state.selected_movie = None

        st.rerun()

    if st.session_state.active_heroine:

        heroine_name = st.session_state.active_heroine

        st.markdown(
            f"<h2 class='section-title'>{html.escape(heroine_name.upper())}</h2>",
            unsafe_allow_html=True
        )

        aliases = tuple(
            HEROINE_ALIASES.get(heroine_name, [])
        )

        with st.spinner("Finding heroine movies..."):

            heroine_id = search_person_id(
                heroine_name,
                aliases
            )

            if heroine_id:
                movies = get_person_movies(
                    heroine_id,
                    language,
                    "Heroine"
                )
            else:
                movies = []

        show_movies(
            movies,
            f"heroine_{normalize_name(heroine_name)}_{language}"
        )

# =====================================================
# MOVIE SONGS
# =====================================================

elif navigation == "🎵 MOVIE SONGS":

    show_movie_songs(language)

# =====================================================
# FOOTER
# =====================================================

st.html("""
<div class="luxury-footer">
    <div class="gold-line"></div>

    <div style="font-family:Cinzel,serif;color:#e8c77b;font-size:19px;">
        LANKE PRADEEP MOVIES
    </div>

    <p>YOUR CINEMA • YOUR EXPERIENCE</p>
    <p>Created by LANKE PRADEEP | AI & ML Project</p>
    <p>Powered by TMDB</p>
</div>
""")
