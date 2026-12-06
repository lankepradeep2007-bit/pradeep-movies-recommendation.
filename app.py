
import streamlit as st

st.set_page_config(
    page_title="PRADEEP MOVIES RECOMMENDATION",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 PRADEEP MOVIES RECOMMENDATION")
st.subheader("Discover movies of your favourite heroes!")
st.write("Explore original Telugu and Hindi movies with cast and character details.")

# Movie database
MOVIES = [
    {
        "language": "Telugu",
        "movie": "Eeswar",
        "year": 2002,
        "hero": "Prabhas",
        "hero_character": "Eeswar",
        "heroine": "Sridevi Vijaykumar",
        "heroine_character": "Indu",
        "villain": "Raghuvaran",
        "villain_character": "Not verified"
    },
    {
        "language": "Telugu",
        "movie": "Raghavendra",
        "year": 2003,
        "hero": "Prabhas",
        "hero_character": "Raghavendra",
        "heroine": "Anshu",
        "heroine_character": "Shweta",
        "villain": "Not verified",
        "villain_character": "Not verified"
    },
    {
        "language": "Telugu",
        "movie": "Varsham",
        "year": 2004,
        "hero": "Prabhas",
        "hero_character": "Venkat",
        "heroine": "Trisha Krishnan",
        "heroine_character": "Sailaja",
        "villain": "Gopichand",
        "villain_character": "Bhadranna"
    },
    {
        "language": "Telugu",
        "movie": "Adavi Ramudu",
        "year": 2004,
        "hero": "Prabhas",
        "hero_character": "Ramudu",
        "heroine": "Aarti Agarwal",
        "heroine_character": "Madhu",
        "villain": "Not verified",
        "villain_character": "Not verified"
    },
    {
        "language": "Telugu",
        "movie": "Chakram",
        "year": 2005,
        "hero": "Prabhas",
        "hero_character": "Chakram",
        "heroine": "Asin",
        "heroine_character": "Lakshmi",
        "villain": "Not verified",
        "villain_character": "Not verified"
    },
    {
        "language": "Telugu",
        "movie": "Chatrapathi",
        "year": 2005,
        "hero": "Prabhas",
        "hero_character": "Sivaji / Chatrapathi",
        "heroine": "Shriya Saran",
        "heroine_character": "Neelu",
        "villain": "Narendra Jha",
        "villain_character": "Baji Rao"
    },
    {
        "language": "Telugu",
        "movie": "Pournami",
        "year": 2006,
        "hero": "Prabhas",
        "hero_character": "Sivakesava Naidu",
        "heroine": "Trisha Krishnan",
        "heroine_character": "Pournami",
        "villain": "Not verified",
        "villain_character": "Not verified"
    },
    {
        "language": "Telugu",
        "movie": "Yogi",
        "year": 2007,
        "hero": "Prabhas",
        "hero_character": "Eeswar Prasad / Yogi",
        "heroine": "Nayanthara",
        "heroine_character": "Nandini",
        "villain": "Not verified",
        "villain_character": "Not verified"
    },
    {
        "language": "Telugu",
        "movie": "Munna",
        "year": 2007,
        "hero": "Prabhas",
        "hero_character": "Munna",
        "heroine": "Ileana D'Cruz",
        "heroine_character": "Nidhi",
        "villain": "Prakash Raj",
        "villain_character": "Kakha"
    },
    {
        "language": "Telugu",
        "movie": "Bujjigadu",
        "year": 2008,
        "hero": "Prabhas",
        "hero_character": "Bujji",
        "heroine": "Trisha Krishnan",
        "heroine_character": "Chitti",
        "villain": "Mohan Babu",
        "villain_character": "Sivanna"
    },
    {
        "language": "Telugu",
        "movie": "Billa",
        "year": 2009,
        "hero": "Prabhas",
        "hero_character": "Billa / Ranga",
        "heroine": "Anushka Shetty",
        "heroine_character": "Maya",
        "villain": "Rahman",
        "villain_character": "Ranjith"
    },
    {
        "language": "Telugu",
        "movie": "Ek Niranjan",
        "year": 2009,
        "hero": "Prabhas",
        "hero_character": "Chotu",
        "heroine": "Kangana Ranaut",
        "heroine_character": "Sameera",
        "villain": "Sonu Sood",
        "villain_character": "Johnny Bhai"
    },
    {
        "language": "Telugu",
        "movie": "Darling",
        "year": 2010,
        "hero": "Prabhas",
        "hero_character": "Prabha",
        "heroine": "Kajal Aggarwal",
        "heroine_character": "Nandini",
        "villain": "Prabhu",
        "villain_character": "Not verified"
    },
    {
        "language": "Telugu",
        "movie": "Mr. Perfect",
        "year": 2011,
        "hero": "Prabhas",
        "hero_character": "Vicky",
        "heroine": "Kajal Aggarwal",
        "heroine_character": "Priya",
        "villain": "Not applicable",
        "villain_character": "Not applicable"
    },
    {
        "language": "Telugu",
        "movie": "Rebel",
        "year": 2012,
        "hero": "Prabhas",
        "hero_character": "Rishi / Rebel",
        "heroine": "Tamannaah Bhatia",
        "heroine_character": "Nandini",
        "villain": "Mukesh Rishi",
        "villain_character": "Jairam"
    },
    {
        "language": "Telugu",
        "movie": "Mirchi",
        "year": 2013,
        "hero": "Prabhas",
        "hero_character": "Jai",
        "heroine": "Anushka Shetty",
        "heroine_character": "Vennela",
        "villain": "Sampath Raj",
        "villain_character": "Uma"
    },
    {
        "language": "Telugu",
        "movie": "Baahubali: The Beginning",
        "year": 2015,
        "hero": "Prabhas",
        "hero_character": "Shivudu / Amarendra Baahubali",
        "heroine": "Tamannaah Bhatia",
        "heroine_character": "Avanthika",
        "villain": "Rana Daggubati",
        "villain_character": "Bhallaladeva"
    },
    {
        "language": "Telugu",
        "movie": "Baahubali 2: The Conclusion",
        "year": 2017,
        "hero": "Prabhas",
        "hero_character": "Amarendra / Mahendra Baahubali",
        "heroine": "Anushka Shetty",
        "heroine_character": "Devasena",
        "villain": "Rana Daggubati",
        "villain_character": "Bhallaladeva"
    },
    {
        "language": "Telugu",
        "movie": "Saaho",
        "year": 2019,
        "hero": "Prabhas",
        "hero_character": "Ashok Chakravarthy / Saaho",
        "heroine": "Shraddha Kapoor",
        "heroine_character": "Amritha Nair",
        "villain": "Arun Vijay",
        "villain_character": "Roy"
    },
    {
        "language": "Telugu",
        "movie": "Radhe Shyam",
        "year": 2022,
        "hero": "Prabhas",
        "hero_character": "Vikramaditya",
        "heroine": "Pooja Hegde",
        "heroine_character": "Prerana",
        "villain": "Not applicable",
        "villain_character": "Not applicable"
    },
    {
        "language": "Telugu",
        "movie": "Adipurush",
        "year": 2023,
        "hero": "Prabhas",
        "hero_character": "Raghava",
        "heroine": "Kriti Sanon",
        "heroine_character": "Janaki",
        "villain": "Saif Ali Khan",
        "villain_character": "Lankesh"
    },
    {
        "language": "Telugu",
        "movie": "Salaar: Part 1 - Ceasefire",
        "year": 2023,
        "hero": "Prabhas",
        "hero_character": "Deva",
        "heroine": "Shruti Haasan",
        "heroine_character": "Aadhya",
        "villain": "Prithviraj Sukumaran",
        "villain_character": "Vardha"
    },
    {
        "language": "Telugu",
        "movie": "Kalki 2898 AD",
        "year": 2024,
        "hero": "Prabhas",
        "hero_character": "Bhairava",
        "heroine": "Not applicable",
        "heroine_character": "Not applicable",
        "villain": "Kamal Haasan",
        "villain_character": "Supreme Yaskin"
    },
    {
        "language": "Telugu",
        "movie": "Gangotri",
        "year": 2003,
        "hero": "Allu Arjun",
        "hero_character": "Simhadri",
        "heroine": "Aditi Agarwal",
        "heroine_character": "Gangotri",
        "villain": "Prakash Raj",
        "villain_character": "Neelakantha Naidu"
    },
    {
        "language": "Telugu",
        "movie": "Arya",
        "year": 2004,
        "hero": "Allu Arjun",
        "hero_character": "Arya",
        "heroine": "Anu Mehta",
        "heroine_character": "Geetha",
        "villain": "Siva Balaji",
        "villain_character": "Ajay"
    },
    {
        "language": "Telugu",
        "movie": "Bunny",
        "year": 2005,
        "hero": "Allu Arjun",
        "hero_character": "Bunny",
        "heroine": "Gowri Munjal",
        "heroine_character": "Mahalakshmi",
        "villain": "Prakash Raj",
        "villain_character": "Somaraju"
    },
    {
        "language": "Telugu",
        "movie": "Happy",
        "year": 2006,
        "hero": "Allu Arjun",
        "hero_character": "Bunny",
        "heroine": "Genelia D'Souza",
        "heroine_character": "Madhumati",
        "villain": "Manoj Bajpayee",
        "villain_character": "Appala Naidu"
    },
    {
        "language": "Telugu",
        "movie": "Desamuduru",
        "year": 2007,
        "hero": "Allu Arjun",
        "hero_character": "Bala Govind",
        "heroine": "Hansika Motwani",
        "heroine_character": "Vaishali",
        "villain": "Pradeep Rawat",
        "villain_character": "Tambi Durai"
    },
    {
        "language": "Telugu",
        "movie": "Parugu",
        "year": 2008,
        "hero": "Allu Arjun",
        "hero_character": "Krishna",
        "heroine": "Sheela",
        "heroine_character": "Meenakshi",
        "villain": "Prakash Raj",
        "villain_character": "Yashoda's father"
    },
    {
        "language": "Telugu",
        "movie": "Arya 2",
        "year": 2009,
        "hero": "Allu Arjun",
        "hero_character": "Arya",
        "heroine": "Kajal Aggarwal",
        "heroine_character": "Geetha",
        "villain": "Mukesh Rishi",
        "villain_character": "Raji Reddy"
    },
    {
        "language": "Telugu",
        "movie": "Vedam",
        "year": 2010,
        "hero": "Allu Arjun",
        "hero_character": "Anand / Cable Raju",
        "heroine": "Anushka Shetty",
        "heroine_character": "Saroja",
        "villain": "Not applicable",
        "villain_character": "Not applicable"
    },
    {
        "language": "Telugu",
        "movie": "Badrinath",
        "year": 2011,
        "hero": "Allu Arjun",
        "hero_character": "Badrinath",
        "heroine": "Tamannaah Bhatia",
        "heroine_character": "Alakananda",
        "villain": "Kelly Dorji",
        "villain_character": "Bheeshma"
    },
    {
        "language": "Telugu",
        "movie": "Julayi",
        "year": 2012,
        "hero": "Allu Arjun",
        "hero_character": "Ravindra Narayan",
        "heroine": "Ileana D'Cruz",
        "heroine_character": "Madhu",
        "villain": "Sonu Sood",
        "villain_character": "Bittu"
    },
    {
        "language": "Telugu",
        "movie": "Iddarammayilatho",
        "year": 2013,
        "hero": "Allu Arjun",
        "hero_character": "Sanjay",
        "heroine": "Amala Paul",
        "heroine_character": "Komali",
        "villain": "Rao Ramesh",
        "villain_character": "Not verified"
    },
    {
        "language": "Telugu",
        "movie": "Race Gurram",
        "year": 2014,
        "hero": "Allu Arjun",
        "hero_character": "Lucky",
        "heroine": "Shruti Haasan",
        "heroine_character": "Spandana",
        "villain": "Ravi Kishan",
        "villain_character": "Maddali Shiva Reddy"
    },
    {
        "language": "Telugu",
        "movie": "S/O Satyamurthy",
        "year": 2015,
        "hero": "Allu Arjun",
        "hero_character": "Viraj Anand",
        "heroine": "Samantha Ruth Prabhu",
        "heroine_character": "Sameera",
        "villain": "Upendra",
        "villain_character": "Devaraj"
    },
    {
        "language": "Telugu",
        "movie": "Sarrainodu",
        "year": 2016,
        "hero": "Allu Arjun",
        "hero_character": "Gana",
        "heroine": "Rakul Preet Singh",
        "heroine_character": "Jaanu",
        "villain": "Aadhi Pinisetty",
        "villain_character": "Vairam Dhanush"
    },
    {
        "language": "Telugu",
        "movie": "DJ: Duvvada Jagannadham",
        "year": 2017,
        "hero": "Allu Arjun",
        "hero_character": "Duvvada Jagannadham",
        "heroine": "Pooja Hegde",
        "heroine_character": "Pooja",
        "villain": "Rao Ramesh",
        "villain_character": "Royyala Naidu"
    },
    {
        "language": "Telugu",
        "movie": "Naa Peru Surya",
        "year": 2018,
        "hero": "Allu Arjun",
        "hero_character": "Surya",
        "heroine": "Anu Emmanuel",
        "heroine_character": "Varsha",
        "villain": "Arjun Sarja",
        "villain_character": "Challa"
    },
    {
        "language": "Telugu",
        "movie": "Ala Vaikunthapurramuloo",
        "year": 2020,
        "hero": "Allu Arjun",
        "hero_character": "Bantu",
        "heroine": "Pooja Hegde",
        "heroine_character": "Amulya",
        "villain": "Samuthirakani",
        "villain_character": "Appala Naidu"
    },
    {
        "language": "Telugu",
        "movie": "Pushpa: The Rise",
        "year": 2021,
        "hero": "Allu Arjun",
        "hero_character": "Pushpa Raj",
        "heroine": "Rashmika Mandanna",
        "heroine_character": "Srivalli",
        "villain": "Fahadh Faasil",
        "villain_character": "Bhanwar Singh Shekhawat"
    },
    {
        "language": "Telugu",
        "movie": "Pushpa 2: The Rule",
        "year": 2024,
        "hero": "Allu Arjun",
        "hero_character": "Pushpa Raj",
        "heroine": "Rashmika Mandanna",
        "heroine_character": "Srivalli",
        "villain": "Fahadh Faasil",
        "villain_character": "Bhanwar Singh Shekhawat"
    }
]

# Additional heroes from the earlier project.
TELUGU_HEROES = [
    "Prabhas", "Allu Arjun", "Jr NTR", "Ram Charan",
    "Mahesh Babu", "Pawan Kalyan", "Chiranjeevi",
    "Nani", "Vijay Deverakonda", "Ravi Teja",
    "Nagarjuna", "Venkatesh", "Ram Pothineni",
    "Naga Chaitanya", "Adivi Sesh"
]

HINDI_HEROES = [
    "Shah Rukh Khan", "Salman Khan", "Aamir Khan",
    "Akshay Kumar", "Hrithik Roshan", "Ajay Devgn",
    "Ranbir Kapoor", "Ranveer Singh", "Varun Dhawan",
    "Tiger Shroff", "Shahid Kapoor", "Kartik Aaryan",
    "Ayushmann Khurrana", "Vicky Kaushal"
]

language = st.selectbox(
    "🌐 Select Language",
    ["Telugu", "Hindi"]
)

if language == "Telugu":
    hero_options = TELUGU_HEROES
else:
    hero_options = HINDI_HEROES

hero = st.selectbox("⭐ Select Favourite Hero", hero_options)

search = st.text_input("🔍 Search movie name")

all_years = sorted(
    {m["year"] for m in MOVIES if m["language"] == language},
    reverse=True
)

year_choice = st.selectbox(
    "📅 Filter by year",
    ["All Years"] + all_years
)

if st.button("🎬 Show Movies", type="primary"):
    results = [
        m for m in MOVIES
        if m["language"] == language
        and m["hero"] == hero
        and search.lower() in m["movie"].lower()
        and (
            year_choice == "All Years"
            or m["year"] == year_choice
        )
    ]

    if results:
        st.success(f"Found {len(results)} movie(s)")

        for m in results:
            with st.container(border=True):
                st.subheader("🎥 " + m["movie"])
                st.caption(f"📅 Release year: {m['year']}")

                col1, col2 = st.columns(2)

                with col1:
                    st.markdown("### ⭐ Hero")
                    st.write(m["hero"])
                    st.write("Character:", m["hero_character"])

                    st.markdown("### 🌸 Heroine")
                    st.write(m["heroine"])
                    st.write("Character:", m["heroine_character"])

                with col2:
                    st.markdown("### 😈 Villain")
                    st.write(m["villain"])
                    st.write("Character:", m["villain_character"])
    else:
        st.warning(
            "No movie records are available for this hero yet. "
            "More filmography records will be added."
        )

st.divider()
st.caption(
    "Created by Pradeep | AI & ML Project 🎬"
)
