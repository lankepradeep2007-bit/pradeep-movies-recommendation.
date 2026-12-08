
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
from pathlib import PurePosixPath
from supabase import create_client

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="LANKE PRADEEP MOVIES",
    page_icon="🎬",
    layout="wide"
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
