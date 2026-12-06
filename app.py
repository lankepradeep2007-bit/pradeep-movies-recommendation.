
import streamlit as st

st.set_page_config(
    page_title="PRADEEP MOVIES RECOMMENDATION",
    page_icon="🎬",
    layout="wide"
)

# Page heading
st.title("🎬 PRADEEP MOVIES RECOMMENDATION")
st.subheader("Discover movies of your favourite heroes!")
st.write("Choose your language and favourite hero to explore movies.")

# Telugu and Hindi heroes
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

# Movie database
MOVIES = [
    {
        "language": "Telugu",
        "hero": "Prabhas",
        "movie": "Eeswar",
        "year": 2002,
        "hero_character": "Eeswar",
        "heroine": "Sridevi Vijaykumar",
        "heroine_character": "Indu",
        "villain": "Not listed",
        "villain_character": "Not listed"
    },
    {
        "language": "Telugu",
        "hero": "Prabhas",
        "movie": "Mirchi",
        "year": 2013,
        "hero_character": "Jai",
        "heroine": "Anushka Shetty",
        "heroine_character": "Vennela",
        "villain": "Sampath Raj",
        "villain_character": "Uma"
    },
    {
        "language": "Telugu",
        "hero": "Prabhas",
        "movie": "Baahubali: The Beginning",
        "year": 2015,
        "hero_character": "Shivudu / Amarendra Baahubali",
        "heroine": "Tamannaah Bhatia",
        "heroine_character": "Avanthika",
        "villain": "Rana Daggubati",
        "villain_character": "Bhallaladeva"
    },
    {
        "language": "Telugu",
        "hero": "Prabhas",
        "movie": "Salaar: Part 1 - Ceasefire",
        "year": 2023,
        "hero_character": "Deva",
        "heroine": "Shruti Haasan",
        "heroine_character": "Aadhya",
        "villain": "Prithviraj Sukumaran",
        "villain_character": "Vardha"
    },
    {
        "language": "Telugu",
        "hero": "Allu Arjun",
        "movie": "Arya",
        "year": 2004,
        "hero_character": "Arya",
        "heroine": "Anu Mehta",
        "heroine_character": "Geetha",
        "villain": "Siva Balaji",
        "villain_character": "Ajay"
    },
    {
        "language": "Telugu",
        "hero": "Allu Arjun",
        "movie": "Race Gurram",
        "year": 2014,
        "hero_character": "Lucky",
        "heroine": "Shruti Haasan",
        "heroine_character": "Spandana",
        "villain": "Ravi Kishan",
        "villain_character": "Maddali Shiva Reddy"
    },
    {
        "language": "Telugu",
        "hero": "Allu Arjun",
        "movie": "Pushpa: The Rise",
        "year": 2021,
        "hero_character": "Pushpa Raj",
        "heroine": "Rashmika Mandanna",
        "heroine_character": "Srivalli",
        "villain": "Fahadh Faasil",
        "villain_character": "Bhanwar Singh Shekhawat"
    },
    {
        "language": "Telugu",
        "hero": "Jr NTR",
        "movie": "Temper",
        "year": 2015,
        "hero_character": "Daya",
        "heroine": "Kajal Aggarwal",
        "heroine_character": "Shanvi",
        "villain": "Prakash Raj",
        "villain_character": "Waltair Vasu"
    },
    {
        "language": "Telugu",
        "hero": "Jr NTR",
        "movie": "Janatha Garage",
        "year": 2016,
        "hero_character": "Anand",
        "heroine": "Samantha Ruth Prabhu",
        "heroine_character": "Anu",
        "villain": "Unni Mukundan",
        "villain_character": "Raghava"
    },
    {
        "language": "Telugu",
        "hero": "Ram Charan",
        "movie": "Magadheera",
        "year": 2009,
        "hero_character": "Kala Bhairava / Harsha",
        "heroine": "Kajal Aggarwal",
        "heroine_character": "Mithravinda / Indu",
        "villain": "Dev Gill",
        "villain_character": "Ranadev Billa"
    },
    {
        "language": "Telugu",
        "hero": "Mahesh Babu",
        "movie": "Bharat Ane Nenu",
        "year": 2018,
        "hero_character": "Bharat Ram",
        "heroine": "Kiara Advani",
        "heroine_character": "Vasumathi",
        "villain": "Prakash Raj",
        "villain_character": "Varadarajulu"
    },
    {
        "language": "Hindi",
        "hero": "Shah Rukh Khan",
        "movie": "Dilwale Dulhania Le Jayenge",
        "year": 1995,
        "hero_character": "Raj Malhotra",
        "heroine": "Kajol",
        "heroine_character": "Simran Singh",
        "villain": "Amrish Puri",
        "villain_character": "Chaudhary Baldev Singh"
    },
    {
        "language": "Hindi",
        "hero": "Aamir Khan",
        "movie": "Dangal",
        "year": 2016,
        "hero_character": "Mahavir Singh Phogat",
        "heroine": "Fatima Sana Shaikh",
        "heroine_character": "Geeta Phogat",
        "villain": "Not applicable",
        "villain_character": "Not applicable"
    },
    {
        "language": "Hindi",
        "hero": "Salman Khan",
        "movie": "Bajrangi Bhaijaan",
        "year": 2015,
        "hero_character": "Pawan Kumar Chaturvedi",
        "heroine": "Kareena Kapoor Khan",
        "heroine_character": "Rasika",
        "villain": "Not applicable",
        "villain_character": "Not applicable"
    },
    {
        "language": "Hindi",
        "hero": "Hrithik Roshan",
        "movie": "War",
        "year": 2019,
        "hero_character": "Kabir",
        "heroine": "Vaani Kapoor",
        "heroine_character": "Naina",
        "villain": "Tiger Shroff",
        "villain_character": "Khalid"
    },
    {
        "language": "Hindi",
        "hero": "Ranbir Kapoor",
        "movie": "Animal",
        "year": 2023,
        "hero_character": "Ranvijay Singh",
        "heroine": "Rashmika Mandanna",
        "heroine_character": "Geetanjali",
        "villain": "Bobby Deol",
        "villain_character": "Abrar Haque"
    }
]

# Language selection
language = st.selectbox(
    "🌐 Select Language",
    ["Telugu", "Hindi"]
)

# Hero selection
hero = st.selectbox(
    "⭐ Select Favourite Hero",
    HEROES[language]
)

# Recommend button
if st.button("🎬 Recommend Movies", type="primary"):

    results = [
        movie for movie in MOVIES
        if movie["language"] == language
        and movie["hero"] == hero
    ]

    st.divider()
    st.header("🎥 Recommended Movies of " + hero)

    if results:
        for movie in results:
            st.subheader(
                "🎬 " + movie["movie"] +
                " (" + str(movie["year"]) + ")"
            )

            st.write(
                "⭐ Hero: " + movie["hero"] +
                " — " + movie["hero_character"]
            )

            st.write(
                "🌸 Heroine: " + movie["heroine"] +
                " — " + movie["heroine_character"]
            )

            st.write(
                "😈 Villain: " + movie["villain"] +
                " — " + movie["villain_character"]
            )

            st.divider()

    else:
        st.warning(
            "Movie records for this hero have not "
            "been added yet. More verified movies "
            "will be added to the database."
        )

st.caption("Created by Pradeep | AI & ML Project 🎬")
