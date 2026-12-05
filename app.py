 
import streamlit as st

st.set_page_config(
    page_title="PRADEEP MOVIES RECOMMENDATION",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 PRADEEP MOVIES RECOMMENDATION")
st.subheader("Discover movies of your favourite heroes!")
st.write("Choose a language and your favourite hero to get movie recommendations.")

movies = {
    "Telugu": {
        "Prabhas": ["Baahubali", "Salaar", "Kalki 2898 AD", "Mirchi", "Darling"],
        "Allu Arjun": ["Pushpa", "Ala Vaikunthapurramuloo", "Race Gurram", "Sarrainodu", "DJ"],
        "Jr NTR": ["RRR", "Devara", "Janatha Garage", "Temper", "Aravinda Sametha"],
        "Ram Charan": ["RRR", "Magadheera", "Rangasthalam", "Dhruva", "Naayak"],
        "Mahesh Babu": ["Pokiri", "Srimanthudu", "Okkadu", "Dookudu", "Guntur Kaaram"],
        "Pawan Kalyan": ["Gabbar Singh", "Tholi Prema", "Attarintiki Daredi", "OG", "Vakeel Saab"],
        "Chiranjeevi": ["Indra", "Tagore", "Khaidi No. 150", "Waltair Veerayya", "Sye Raa"],
        "Nani": ["Jersey", "Dasara", "Hi Nanna", "Eega", "Bhale Bhale Magadivoy"],
        "Vijay Deverakonda": ["Arjun Reddy", "Geetha Govindam", "Dear Comrade", "Taxiwaala", "Liger"],
        "Ravi Teja": ["Vikramarkudu", "Krack", "Dhamaka", "Kick", "Raja The Great"],
        "Nagarjuna": ["Manam", "Soggade Chinni Nayana", "Oopiri", "Shiva", "Ninne Pelladata"],
        "Venkatesh": ["Drushyam", "F2", "Guru", "Narappa", "Sankranthiki Vasthunam"],
        "Ram Pothineni": ["iSmart Shankar", "Ready", "Kandireega", "Hello Guru Prema Kosame", "Skanda"],
        "Naga Chaitanya": ["Majili", "Love Story", "Ye Maaya Chesave", "100% Love", "Thandel"],
        "Adivi Sesh": ["Goodachari", "Major", "HIT 2", "Kshanam", "Evaru"]
    },

    "Hindi": {
        "Shah Rukh Khan": ["Jawan", "Pathaan", "Chennai Express", "Dunki", "Raees"],
        "Salman Khan": ["Bajrangi Bhaijaan", "Sultan", "Tiger Zinda Hai", "Dabangg", "Kick"],
        "Aamir Khan": ["Dangal", "3 Idiots", "PK", "Ghajini", "Taare Zameen Par"],
        "Akshay Kumar": ["Hera Pheri", "Sooryavanshi", "Kesari", "Baby", "Airlift"],
        "Hrithik Roshan": ["War", "Krrish", "Dhoom 2", "Super 30", "Bang Bang"],
        "Ajay Devgn": ["Singham", "Drishyam", "Tanhaji", "Raid", "Shaitaan"],
        "Ranbir Kapoor": ["Animal", "Sanju", "Brahmastra", "Barfi", "Yeh Jawaani Hai Deewani"],
        "Ranveer Singh": ["Padmaavat", "Simmba", "Gully Boy", "83", "Bajirao Mastani"],
        "Varun Dhawan": ["Badlapur", "October", "Bhediya", "Jugjugg Jeeyo", "Baby John"],
        "Tiger Shroff": ["War", "Baaghi", "Heropanti", "Ganapath", "Flying Jatt"],
        "Shahid Kapoor": ["Kabir Singh", "Jab We Met", "Haider", "Padmaavat", "Deva"],
        "Kartik Aaryan": ["Bhool Bhulaiyaa 2", "Sonu Ke Titu Ki Sweety", "Satyaprem Ki Katha", "Chandu Champion", "Pati Patni Aur Woh"],
        "Ayushmann Khurrana": ["Andhadhun", "Dream Girl", "Article 15", "Bala", "Badhaai Ho"],
        "Vicky Kaushal": ["Uri", "Sam Bahadur", "Sardar Udham", "Raazi", "Zara Hatke Zara Bachke"]
    }
}

language = st.selectbox(
    "🌐 Choose your language",
    list(movies.keys())
)

hero = st.selectbox(
    "⭐ Choose your favourite hero",
    list(movies[language].keys())
)

if st.button("🎬 Recommend Movies", type="primary"):
    st.success(f"Movies of {hero}")

    selected_movies = movies[language][hero]

    col1, col2 = st.columns(2)

    for index, movie in enumerate(selected_movies):
        if index % 2 == 0:
            with col1:
                st.subheader(f"🎥 {movie}")
        else:
            with col2:
                st.subheader(f"🎥 {movie}")

st.divider()
st.caption("Made with ❤️ by PRADEEP | Telugu & Hindi Movie Recommendations")

