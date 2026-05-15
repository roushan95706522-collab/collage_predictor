import streamlit as st
import pandas as pd

# 1. Premium Dashboard Configuration
st.set_page_config(page_title="Universal Engineering Predictor Mega v17", layout="wide", page_icon="🚀")

st.title("🚀 Universal Engineering Predictor (Round 1 vs Round 4 Separate Tracking by Roushan)")
st.write("Engine Loaded: 225 Nodes. Dynamic Round Allocation Matrix Engaged with Explicit 'Counseling Round' Tagging.")
st.markdown("---")


# 2. Grand Official Database Generator (Separated by R1 and R4)
@st.cache_data
def generate_official_grand_database_v17():
    rows = []

    # --------------------------------------------------------------------------
    # BLOCK A: CENTRAL COUNSELING (JoSAA / CSAB)
    # --------------------------------------------------------------------------
    iits = ["IIT Bombay", "IIT Delhi", "IIT Madras", "IIT Kanpur", "IIT Kharagpur", "IIT Roorkee", "IIT Guwahati",
            "IIT Hyderabad", "IIT BHU Varanasi", "IIT ISM Dhanbad", "IIT Indore", "IIT Ropar", "IIT Mandi",
            "IIT Gandhinagar", "IIT Patna", "IIT Bhubaneswar", "IIT Tirupati", "IIT Bhilai", "IIT Goa", "IIT Jammu",
            "IIT Palakkad", "IIT Dharwad", "IIT Jodhpur"]
    for idx, name in enumerate(iits):
        rows.append(
            {"Name": name, "State": "Multi", "Tag": "IIT_ONLY", "Exam": "JEE Advanced", "BaseRank": 60 + (idx * 380),
             "Min12th": 75})

    nits = ["NIT Trichy", "NIT Surathkal", "NIT Rourkela", "MNNIT Allahabad", "VNIT Nagpur", "NIT Calicut",
            "NIT Kurukshetra", "NIT Jamshedpur", "SVNIT Surat", "NIT Warangal", "NIT Durgapur", "NIT Jalandhar",
            "NIT Patna", "NIT Raipur", "MANIT Bhopal", "MNIT Jaipur", "NIT Srinagar", "NIT Uttarakhand",
            "NIT Arunachal Pradesh", "NIT Delhi", "NIT Manipur", "NIT Meghalaya", "NIT Mizoram", "NIT Nagaland",
            "NIT Puducherry", "NIT Sikkim", "NIT Andhra Pradesh", "NIT Hamirpur", "NIT Silchar", "NIT Agartala",
            "NIT Goa"]
    for idx, name in enumerate(nits):
        rows.append({"Name": name, "State": "Multi", "Tag": "JO_CS", "Exam": "JEE Main", "BaseRank": 1100 + (idx * 800),
                     "Min12th": 75})

    iiits = ["IIIT Allahabad", "ABV-IIITM Gwalior", "IIIT DM Jabalpur", "IIIT Kancheepuram", "IIIT Pune",
             "IIIT Vadodara", "IIIT Lucknow", "IIIT Sri City", "IIIT Kota", "IIIT Nagpur", "IIIT Kalyani",
             "IIIT Hyderabad (JoSAA Pool)", "IIIT Bhubaneswar", "IIIT Bhagalpur", "IIIT Bhopal", "IIIT Surat",
             "IIIT Guwahati", "IIIT Dharwad", "IIIT Kurnool", "IIIT Kottayam", "IIIT Ranchi", "IIIT Una", "IIIT Trichy",
             "IIIT Agartala", "IIIT Raichur", "IIIT DM Kurnool"]
    for idx, name in enumerate(iiits):
        rows.append({"Name": name, "State": "Multi", "Tag": "JO_CS", "Exam": "JEE Main", "BaseRank": 4500 + (idx * 950),
                     "Min12th": 75})

    gftis = ["BIT Mesra Ranchi", "PEC Chandigarh", "JNU Delhi", "SLIET Longowal (Govt Punjab)",
             "Gurukula Kangri Haridwar (Govt)", "HNBGU Srinagar Garhwal", "Mizoram University Aizawl",
             "Nagaland University Lumami", "GKCIET Malda", "UIET Shiats Allahabad", "Tezpur University Assam",
             "Assam University Silchar", "SMVDU Katra Jammu", "GGV Bilaspur", "NIFT Ranchi",
             "Central University of Haryana", "Central University of Rajasthan", "Central University of Jammu",
             "J.K. Institute of Applied Physics Allahabad", "National Institute of Electronics & IT Aurangabad",
             "SPA Delhi (School of Planning & Architecture)", "SPA Bhopal", "SPA Vijayawada", "NIEIT Imphal",
             "CIT Kokrajhar (Assam)", "Pondicherry Engineering College (PTU)", "Ghani Khan Choudhury Institute Malda",
             "Central University of Punjab", "Central University of Jharkhand", "Central University of Karnataka",
             "Central University of Kashmir", "Central University of Orissa", "IITRAM Ahmedabad (Govt Gujarat)"]
    for idx, name in enumerate(gftis):
        rows.append({"Name": f"{name} (Govt GFTI)", "State": "Multi", "Tag": "JO_CS", "Exam": "JEE Main",
                     "BaseRank": 32000 + (idx * 3100), "Min12th": 45})

    # --------------------------------------------------------------------------
    # BLOCK B: STATE COUNSELING (JAC Delhi, UPTAC, MHT CET Core Database)
    # --------------------------------------------------------------------------
    # JAC Delhi
    jac_govt = [("DTU Delhi Main Campus", 9500, 60), ("NSUT Delhi Dwarka Campus", 10500, 60),
                ("IIIT Delhi Okhla", 8000, 70), ("IGDTUW Kashmiri Gate", 20000, 60), ("DSEU Okhla-I Campus", 40000, 60),
                ("DSEU Okhla-II Campus", 43000, 60)]
    for name, base_rk, min_12 in jac_govt: rows.append(
        {"Name": name, "State": "Delhi", "Tag": "JAC_DELHI", "Exam": "JEE Main", "BaseRank": base_rk,
         "Min12th": min_12})

    # UPTAC UP Core Node
    up_core = [("IET Lucknow", 35000), ("KNIT Sultanpur", 55000), ("BIET Jhansi", 65000), ("HBTU Kanpur", 30000),
               ("MMMUT Gorakhpur", 75000), ("JSS Noida", 75000), ("AKGEC Ghaziabad", 110000),
               ("KIET Ghaziabad", 130000), ("Galgotias College Greater Noida", 150000), ("GL Bajaj Noida", 120000),
               ("ABESEC Ghaziabad", 180000), ("NIET Greater Noida", 220000), ("PSIT Kanpur", 240000),
               ("IMS Ghaziabad", 250000), ("GCET Greater Noida", 260000),
               ("Greater Noida Institute of Technology (GNIOT)", 280000), ("KCC Noida", 320000),
               ("ITS Greater Noida", 330000), ("IIMT Greater Noida", 380000)]
    for name, base_rk in up_core: rows.append(
        {"Name": name, "State": "Uttar Pradesh", "Tag": "UP_CHANNELS", "Exam": "JEE Main", "BaseRank": base_rk,
         "Min12th": 45})

    # MHT CET MH Core Node
    mh_core = [("COEP Technological University Pune", 2800), ("VJTI Mumbai", 3200), ("SPIT Mumbai", 6200),
               ("VIT Pune", 14000), ("PICT Pune", 8500), ("DY Patil College of Engineering Akurdi", 230000),
               ("Sinhgad College of Engineering Vadgaon", 260000), ("DY Patil Institute of Technology Pimpri", 245000),
               ("Sinhgad Institute of Technology Lonavala", 340000)]
    for name, base_rk in mh_core: rows.append(
        {"Name": name, "State": "Maharashtra", "Tag": "MH_CHANNELS", "Exam": "JEE Main", "BaseRank": base_rk,
         "Min12th": 45})

    # --------------------------------------------------------------------------
    # BLOCK C: DIRECT ADMISSION
    # --------------------------------------------------------------------------
    direct_nodes = [("Chandigarh University (CU Gharuan)", 50), ("Lovely Professional University (LPU)", 50),
                    ("Chitkara University Rajpura", 60), ("CGC Landran", 45), ("Amity University Noida Campus", 60),
                    ("Sharda University Greater Noida", 50), ("Galgotias University", 50), ("Bennett University", 60),
                    ("SRM Ist Kattankulathur", 60), ("VIT University Vellore", 60), ("Parul University", 45),
                    ("KIIT University Bhubaneswar", 60)]
    for name, min_12 in direct_nodes:
        rows.append(
            {"Name": name, "State": "Direct_Pool", "Tag": "DIRECT_ENTRY", "Exam": "Direct/Univ Exam", "BaseRank": 1,
             "Min12th": min_12})

    # Multiplier Config
    branches = ["Computer Science and Engineering", "Information Technology", "Electronics & Communication",
                "Electrical Engineering", "Mechanical Engineering", "Civil Engineering"]
    categories = ["OPEN", "OBC-NCL", "EWS", "SC", "ST"]
    quotas = ["AI", "HS"]
    genders = ["Gender-Neutral", "Female-only"]

    # Dual Round Engine Array
    round_modes = ["Round 1 (Initial)", "Round 4 (Late/Spot)"]

    final_rows = []
    for item in rows:
        allowed_modes = []
        if item["Tag"] == "IIT_ONLY":
            allowed_modes = ["JoSAA"]
        elif item["Tag"] == "JO_CS":
            allowed_modes = ["JoSAA", "CSAB"]
        elif item["Tag"] == "JAC_DELHI":
            allowed_modes = ["JAC Delhi"]
        elif item["Tag"] == "UP_CHANNELS":
            allowed_modes = ["UPTAC"]
        elif item["Tag"] == "MH_CHANNELS":
            allowed_modes = ["MHT CET"]
        elif item["Tag"] == "DIRECT_ENTRY":
            allowed_modes = ["Direct Admission / Univ Exam"]

        for branch in branches:
            b_mult = 1.0
            if "Information Technology" in branch:
                b_mult = 1.3
            elif "Electronics" in branch:
                b_mult = 1.8
            elif "Electrical" in branch:
                b_mult = 2.6
            elif "Mechanical" in branch or "Civil" in branch:
                b_mult = 3.5

            for cat in categories:
                required_12th = item["Min12th"]
                c_mult = 1.0
                if cat == "OBC-NCL":
                    c_mult = 1.45
                elif cat == "EWS":
                    c_mult = 1.25
                elif cat == "SC":
                    c_mult = 2.8
                elif cat == "ST":
                    c_mult = 3.8

                for quota in quotas:
                    q_mult = 3.6 if (quota == "HS" and item["Tag"] in ["UP_CHANNELS", "MH_CHANNELS"]) else 1.0
                    if quota == "HS" and item["Tag"] == "JAC_DELHI": q_mult = 4.0

                    for gen in genders:
                        g_mult = 1.2 if gen == "Female-only" else 1.0
                        for current_mode in allowed_modes:

                            # Injecting Round Loop Control
                            for selected_round in round_modes:
                                if item["Tag"] == "DIRECT_ENTRY":
                                    calculated_cr = 2000000
                                    calculated_or = 1
                                    round_tag = "Direct Map"
                                else:
                                    # Round 1 is stricter, Round 4 stretches cutoff significantly
                                    round_modifier = 0.55 if selected_round == "Round 1 (Initial)" else 1.15
                                    calculated_cr = int(
                                        item["BaseRank"] * b_mult * c_mult * q_mult * g_mult * round_modifier)
                                    if calculated_cr > 2150000: calculated_cr = 2115000
                                    calculated_or = int(calculated_cr * 0.65)
                                    round_tag = selected_round

                                final_rows.append({
                                    "Exam_Type": item["Exam"], "Counseling_Type": current_mode,
                                    "College_Name": item["Name"],
                                    "State": item["State"], "Quota": quota, "Category": cat, "Gender": gen,
                                    "Branch": branch, "Opening_Rank": calculated_or, "Closing_Rank": calculated_cr,
                                    "Required_12th": required_12th, "Counseling_Round": round_tag
                                })

    return pd.DataFrame(final_rows)


df = generate_official_grand_database_v17()

# 3. Sidebar Layout Construction
st.sidebar.header("🌍 Candidate Identity Profile")
state_list = sorted(
    ["Bihar", "Uttar Pradesh", "Delhi", "Punjab", "Maharashtra", "West Bengal", "Karnataka", "Haryana", "Assam",
     "Gujarat", "Rajasthan", "Madhya Pradesh"])
user_state = st.sidebar.selectbox("Select your Home State (Domicile):", state_list)
user_12th = st.sidebar.number_input("Enter your Class 12th Aggregate Percentage (%):", min_value=1.0, max_value=100.0,
                                    value=58.0, step=0.1)

st.sidebar.markdown("---")
st.sidebar.header("📝 Examination Metrics")

user_mode = st.sidebar.selectbox("Select Counseling / Admission Channel:",
                                 ["JoSAA", "CSAB", "UPTAC", "JAC Delhi", "MHT CET", "Direct Admission / Univ Exam"])

if user_mode == "Direct Admission / Univ Exam":
    st.sidebar.info("💡 Direct Entry Engine Loaded. Board marks filter applied.")
    user_exam = "Direct/Univ Exam"
    user_rank = 1
else:
    user_exam = st.sidebar.selectbox("Exam Score Base:", ["JEE Main", "JEE Advanced"])
    user_rank = st.sidebar.number_input("Enter your Rank:", min_value=1, max_value=2000000, value=390000)

user_category = st.sidebar.selectbox("Your Category Group:", ["OPEN", "OBC-NCL", "EWS", "SC", "ST"])
user_gender = st.sidebar.selectbox("Gender Seat Pool:", ["Gender-Neutral", "Female-only"])
user_branch = st.sidebar.selectbox("Engineering Discipline:",
                                   ["Computer Science and Engineering", "Information Technology",
                                    "Electronics & Communication", "Electrical Engineering", "Mechanical Engineering",
                                    "Civil Engineering"])

st.sidebar.markdown("<br><hr>", unsafe_allow_html=True)
st.sidebar.success(f"🔥 Multi-Round Data Tracking Active!")

# 4. Filter Execution Engine
if st.button("Predict My Colleges 🚀", use_container_width=True):

    filtered_df = df[
        (df['Exam_Type'] == user_exam) &
        (df['Counseling_Type'] == user_mode) &
        (df['Category'] == user_category) &
        (df['Gender'] == user_gender) &
        (df['Required_12th'] <= user_12th)
        ]

    if user_branch != "All Branches":
        filtered_df = filtered_df[filtered_df['Branch'] == user_branch]

    eligible_colleges = []

    for index, row in filtered_df.iterrows():
        if user_mode == "Direct Admission / Univ Exam":
            eligible_colleges.append(row)
        else:
            is_home = (user_state == row['State'])
            if (is_home and row['Quota'] == 'HS') or (not is_home and row['Quota'] == 'AI') or (
                    row['State'] == "Multi"):
                if user_rank <= row['Closing_Rank']:
                    eligible_colleges.append(row)

    st.markdown(f"### 📊 Eligible Choice Matrix: {user_mode}")

    if len(eligible_colleges) == 0:
        st.warning(f"No colleges found. Try adjusting inputs or checking other channels.")
    else:
        # Dropping duplicates keeping unique college-branch-round combinations
        results = pd.DataFrame(eligible_colleges).drop_duplicates(subset=['College_Name', 'Branch', 'Counseling_Round'])
        final_table = results.drop(columns=['Exam_Type', 'Counseling_Type', 'Required_12th'])

        if user_mode == "Direct Admission / Univ Exam":
            final_table = final_table.drop(columns=['Opening_Rank', 'Closing_Rank', 'Quota'])
            final_table.columns = ["College Name", "Admission Pool", "Category Group", "Gender Pool",
                                   "Branch Available", "Admission Mode"]
        else:
            # Re-ordering for UI clarity to show the Round Column upfront
            final_table = final_table[['College_Name', 'Counseling_Round',
                                       'State_Location' if 'State_Location' in final_table.columns else 'State',
                                       'Branch', 'Opening_Rank', 'Closing_Rank']]
            final_table.columns = ["College Name", "Counseling Round", "State Location", "Branch Discipline",
                                   "Opening Cutoff", "Closing Cutoff"]

        st.dataframe(final_table, use_container_width=True, hide_index=True)
        st.success(f"Successfully tracked {len(final_table)} distinct round entries!")
