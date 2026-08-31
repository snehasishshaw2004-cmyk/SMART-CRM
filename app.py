import streamlit as st
import pandas as pd
from datetime import datetime, date

# ============================================================
# NEXORA CRM - COMPLETE ONE FILE STREAMLIT CRM
# ============================================================

st.set_page_config(
    page_title="Nexora CRM",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# STYLE
# ============================================================

st.markdown("""
<style>
    .stApp {
        background: #f6f8fc;
    }

    [data-testid="stSidebar"] {
        background: #111827;
    }

    [data-testid="stSidebar"] * {
        color: #e5e7eb;
    }

    .brand {
        font-size: 28px;
        font-weight: 800;
        padding: 8px 0 2px 0;
        color: #ffffff;
    }

    .brand span {
        color: #60a5fa;
    }

    .sidebar-small {
        color: #9ca3af;
        font-size: 12px;
        margin-bottom: 18px;
    }

    .page-title {
        font-size: 32px;
        font-weight: 800;
        color: #111827;
        margin-bottom: 2px;
    }

    .page-subtitle {
        color: #6b7280;
        font-size: 14px;
        margin-bottom: 22px;
    }

    .card {
        background: #ffffff;
        border: 1px solid #e5e7eb;
        border-radius: 14px;
        padding: 18px;
        box-shadow: 0 2px 10px rgba(17,24,39,0.04);
    }

    .metric-label {
        color: #6b7280;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: .3px;
    }

    .metric-value {
        color: #111827;
        font-size: 28px;
        font-weight: 800;
        margin-top: 6px;
    }

    .metric-note {
        color: #16a34a;
        font-size: 12px;
        margin-top: 4px;
    }

    .section-title {
        font-size: 20px;
        font-weight: 750;
        color: #111827;
        margin: 22px 0 12px 0;
    }

    .lead-name {
        font-size: 16px;
        font-weight: 750;
        color: #111827;
    }

    .muted {
        color: #6b7280;
        font-size: 12px;
    }

    .pill {
        display: inline-block;
        border-radius: 999px;
        padding: 4px 9px;
        font-size: 11px;
        font-weight: 700;
    }

    .hot { background: #fee2e2; color: #b91c1c; }
    .warm { background: #fef3c7; color: #92400e; }
    .cold { background: #dbeafe; color: #1d4ed8; }

    .activity-box {
        background: white;
        border: 1px solid #e5e7eb;
        border-radius: 12px;
        padding: 13px 15px;
        margin-bottom: 9px;
    }

    .footer {
        text-align: center;
        color: #9ca3af;
        font-size: 11px;
        padding: 25px 0 10px 0;
    }

    div[data-testid="stMetric"] {
        background: white;
        border: 1px solid #e5e7eb;
        padding: 12px 15px;
        border-radius: 12px;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================
# DEMO DATA
# ============================================================

def create_leads():
    rows = [
        ["L-1001","Aarav Mehta","CloudNova Technologies","aarav.mehta@cloudnova.example","+91 98765 41230","SaaS","LinkedIn","Hot",92,"Sales Qualified","2026-08-29"],
        ["L-1002","Riya Kapoor","FinEdge Solutions","riya.kapoor@finedge.example","+91 98123 76450","FinTech","Website","Hot",88,"Sales Qualified","2026-08-28"],
        ["L-1003","Vikram Nair","Medisphere Health","vikram.nair@medisphere.example","+91 99876 23145","Healthcare","Referral","Warm",71,"Contacted","2026-08-27"],
        ["L-1004","Ananya Das","BrightPath Learning","ananya.das@brightpath.example","+91 98310 55221","Education","Webinar","Warm",64,"Contacted","2026-08-25"],
        ["L-1005","Kabir Singh","UrbanCart Retail","kabir.singh@urbancart.example","+91 98911 33872","Retail","Website","Hot",84,"Demo Scheduled","2026-08-30"],
        ["L-1006","Meera Iyer","GreenGrid Energy","meera.iyer@greengrid.example","+91 98450 91822","Energy","LinkedIn","Warm",69,"Qualified","2026-08-26"],
        ["L-1007","Aditya Roy","LogiFleet Systems","aditya.roy@logifleet.example","+91 99032 61743","Logistics","Advertisement","Cold",38,"New","2026-08-20"],
        ["L-1008","Ishita Sharma","DataBridge Analytics","ishita.sharma@databridge.example","+91 98732 11809","Analytics","Referral","Hot",91,"Proposal Sent","2026-08-30"],
        ["L-1009","Arjun Malhotra","SecureStack Labs","arjun.malhotra@securestack.example","+91 98100 45231","Cybersecurity","LinkedIn","Warm",76,"Qualified","2026-08-29"],
        ["L-1010","Neha Verma","TravelSphere India","neha.verma@travelsphere.example","+91 98205 77124","Travel","Website","Cold",42,"New","2026-08-18"],
        ["L-1011","Kunal Shah","RetailPulse","kunal.shah@retailpulse.example","+91 98251 44019","Retail","Email Campaign","Warm",67,"Contacted","2026-08-24"],
        ["L-1012","Sanya Bose","FinCloud Services","sanya.bose@fincloud.example","+91 98300 22941","Finance","Referral","Hot",86,"Demo Scheduled","2026-08-30"],
        ["L-1013","Dev Patel","AutoCore Mobility","dev.patel@autocore.example","+91 99090 66312","Automotive","Advertisement","Cold",31,"New","2026-08-16"],
        ["L-1014","Tanya Joshi","WorkSphere HR","tanya.joshi@worksphere.example","+91 98202 34789","HR Tech","LinkedIn","Warm",73,"Qualified","2026-08-28"],
        ["L-1015","Rahul Menon","AeroLink Systems","rahul.menon@aerolink.example","+91 99450 78321","Technology","Website","Hot",89,"Proposal Sent","2026-08-29"],
        ["L-1016","Nikhil Gupta","ByteWave Software","nikhil.gupta@bytewave.example","+91 98711 34567","Technology","LinkedIn","Hot",87,"Qualified","2026-08-30"],
        ["L-1017","Pooja Reddy","CarePlus Clinics","pooja.reddy@careplus.example","+91 98490 22118","Healthcare","Referral","Warm",72,"Contacted","2026-08-27"],
        ["L-1018","Manav Jain","QuickServe Foods","manav.jain@quickserve.example","+91 98192 77431","Food & Beverage","Website","Cold",44,"New","2026-08-22"],
        ["L-1019","Simran Kaur","PeopleFirst HR","simran.kaur@peoplefirst.example","+91 98720 55189","HR Tech","Webinar","Hot",83,"Demo Scheduled","2026-08-30"],
        ["L-1020","Varun Rao","BuildRight Infra","varun.rao@buildright.example","+91 98860 11234","Construction","Advertisement","Warm",61,"Contacted","2026-08-23"],
        ["L-1021","Divya Menon","EduCore Systems","divya.menon@educore.example","+91 99612 44567","Education","LinkedIn","Hot",90,"Proposal Sent","2026-08-31"],
        ["L-1022","Siddharth Roy","MarketMint Digital","siddharth.roy@marketmint.example","+91 98300 66772","Marketing","Email Campaign","Warm",68,"Qualified","2026-08-29"],
        ["L-1023","Kavya Rao","PureLife Wellness","kavya.rao@purelifewellness.example","+91 98451 77889","Healthcare","Website","Cold",39,"New","2026-08-19"],
        ["L-1024","Yash Agarwal","FinTrust Capital","yash.agarwal@fintrust.example","+91 98104 88990","Finance","Referral","Hot",94,"Sales Qualified","2026-08-31"],
        ["L-1025","Nandini Bose","SmartHome India","nandini.bose@smarthome.example","+91 98310 99881","IoT","Advertisement","Warm",70,"Contacted","2026-08-26"],
        ["L-1026","Harsh Vardhan","FleetPro Logistics","harsh.vardhan@fleetpro.example","+91 99100 33221","Logistics","Website","Hot",82,"Demo Scheduled","2026-08-30"],
        ["L-1027","Mitali Sen","InsightWorks Analytics","mitali.sen@insightworks.example","+91 98360 44551","Analytics","LinkedIn","Warm",74,"Qualified","2026-08-28"],
        ["L-1028","Rohit Bansal","RetailEdge India","rohit.bansal@retailedge.example","+91 98101 55667","Retail","Email Campaign","Cold",47,"New","2026-08-21"],
        ["L-1029","Aisha Khan","CyberShield Technologies","aisha.khan@cybershield.example","+91 98739 66781","Cybersecurity","Referral","Hot",93,"Proposal Sent","2026-08-31"],
        ["L-1030","Saurabh Das","GreenBuild Solutions","saurabh.das@greenbuild.example","+91 98310 77442","Renewable Energy","Webinar","Warm",66,"Contacted","2026-08-25"],
    ]
    return pd.DataFrame(rows, columns=[
        "Lead ID","Name","Company","Email","Phone","Industry",
        "Lead Source","Priority","Score","Status","Last Activity"
    ])

def create_deals():
    rows = [
        ["D-2001","CloudNova CRM Enterprise","CloudNova Technologies","Aarav Mehta",1850000,"Proposal Sent","2026-09-18"],
        ["D-2002","FinEdge Sales Automation","FinEdge Solutions","Riya Kapoor",1250000,"Negotiation","2026-09-12"],
        ["D-2003","UrbanCart Customer Platform","UrbanCart Retail","Kabir Singh",875000,"Demo Scheduled","2026-09-25"],
        ["D-2004","DataBridge Analytics CRM","DataBridge Analytics","Ishita Sharma",2100000,"Proposal Sent","2026-09-10"],
        ["D-2005","FinCloud Service Suite","FinCloud Services","Sanya Bose",950000,"Demo Scheduled","2026-09-28"],
        ["D-2006","AeroLink Sales Platform","AeroLink Systems","Rahul Menon",1450000,"Negotiation","2026-09-08"],
        ["D-2007","GreenGrid Support CRM","GreenGrid Energy","Meera Iyer",680000,"Qualified","2026-10-03"],
        ["D-2008","SecureStack CRM","SecureStack Labs","Arjun Malhotra",1120000,"Qualified","2026-10-06"],
        ["D-2009","ByteWave Customer Success","ByteWave Software","Nikhil Gupta",1650000,"Negotiation","2026-09-15"],
        ["D-2010","CarePlus Patient Engagement","CarePlus Clinics","Pooja Reddy",920000,"Qualified","2026-10-08"],
        ["D-2011","PeopleFirst HR Platform","PeopleFirst HR","Simran Kaur",1380000,"Demo Scheduled","2026-09-20"],
        ["D-2012","EduCore CRM Suite","EduCore Systems","Divya Menon",2250000,"Proposal Sent","2026-09-14"],
        ["D-2013","FinTrust Sales Intelligence","FinTrust Capital","Yash Agarwal",2750000,"Negotiation","2026-09-06"],
        ["D-2014","FleetPro Operations CRM","FleetPro Logistics","Harsh Vardhan",1190000,"Demo Scheduled","2026-09-22"],
        ["D-2015","CyberShield Enterprise","CyberShield Technologies","Aisha Khan",2450000,"Proposal Sent","2026-09-11"],
    ]
    return pd.DataFrame(rows, columns=[
        "Deal ID","Deal","Company","Contact","Amount","Stage","Expected Close"
    ])

def create_activities():
    rows = [
        ["A-01","Ishita Sharma","DataBridge Analytics","Email","Proposal sent","Today, 10:20 AM","High"],
        ["A-02","Aarav Mehta","CloudNova Technologies","Call","Enterprise follow-up","Today, 09:45 AM","High"],
        ["A-03","Sanya Bose","FinCloud Services","Meeting","Product demo","Today, 09:10 AM","Medium"],
        ["A-04","Rahul Menon","AeroLink Systems","Call","Negotiation discussion","Yesterday, 04:30 PM","High"],
        ["A-05","Arjun Malhotra","SecureStack Labs","Email","Technical follow-up","Yesterday, 02:15 PM","Medium"],
        ["A-06","Meera Iyer","GreenGrid Energy","Meeting","Requirements discussion","Yesterday, 11:40 AM","Medium"],
        ["A-07","Ananya Das","BrightPath Learning","Call","Introductory call","28 Aug, 03:20 PM","Low"],
        ["A-08","Yash Agarwal","FinTrust Capital","Meeting","Commercial discussion","Today, 11:15 AM","High"],
        ["A-09","Divya Menon","EduCore Systems","Meeting","Proposal review","Today, 12:05 PM","High"],
        ["A-10","Harsh Vardhan","FleetPro Logistics","Meeting","Product demonstration","Yesterday, 03:40 PM","Medium"],
        ["A-11","Riya Kapoor","FinEdge Solutions","Call","Negotiation follow-up","Yesterday, 01:20 PM","High"],
        ["A-12","Kabir Singh","UrbanCart Retail","Email","Demo confirmation","Today, 08:55 AM","Medium"],
    ]
    return pd.DataFrame(rows, columns=[
        "Activity ID","Contact","Company","Type","Description","Time","Priority"
    ])

if "leads" not in st.session_state:
    st.session_state.leads = create_leads()

if "deals" not in st.session_state:
    st.session_state.deals = create_deals()

if "activities" not in st.session_state:
    st.session_state.activities = create_activities()

# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.markdown(
    '<div class="brand">Nexora<span>CRM</span></div>',
    unsafe_allow_html=True
)
st.sidebar.markdown(
    '<div class="sidebar-small">Sales & Customer Management</div>',
    unsafe_allow_html=True
)

page = st.sidebar.radio(
    "WORKSPACE",
    [
        "📊 Dashboard",
        "👥 Leads",
        "🏢 Companies",
        "💼 Deals",
        "📅 Activities",
        "➕ Add Lead",
        "📈 Reports"
    ]
)

st.sidebar.divider()
st.sidebar.markdown("**CURRENT USER**")
st.sidebar.write("👤 Snehasish Shaw")
st.sidebar.caption("Sales Operations")
st.sidebar.divider()
st.sidebar.caption("Portfolio CRM")
st.sidebar.caption("Demo data is fictional")

# ============================================================
# DASHBOARD
# ============================================================

if page == "📊 Dashboard":

    leads = st.session_state.leads
    deals = st.session_state.deals

    total_leads = len(leads)
    hot_leads = int((leads["Priority"] == "Hot").sum())
    pipeline = deals["Amount"].sum()
    avg_score = leads["Score"].mean()

    st.markdown('<div class="page-title">Good afternoon, Snehasish 👋</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="page-subtitle">Sales overview, lead performance and pipeline health.</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.markdown(f"""
        <div class="card">
            <div class="metric-label">TOTAL LEADS</div>
            <div class="metric-value">{total_leads}</div>
            <div class="metric-note">↑ 12.5% this month</div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown(f"""
        <div class="card">
            <div class="metric-label">OPEN PIPELINE</div>
            <div class="metric-value">₹{pipeline/10000000:.2f} Cr</div>
            <div class="metric-note">↑ 8.4% this month</div>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown(f"""
        <div class="card">
            <div class="metric-label">HOT LEADS</div>
            <div class="metric-value">{hot_leads}</div>
            <div class="metric-note">High conversion potential</div>
        </div>
        """, unsafe_allow_html=True)

    with c4:
        st.markdown(f"""
        <div class="card">
            <div class="metric-label">AVERAGE LEAD SCORE</div>
            <div class="metric-value">{avg_score:.0f}/100</div>
            <div class="metric-note">Healthy lead quality</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Sales Pipeline</div>', unsafe_allow_html=True)

    stage_order = ["New", "Contacted", "Qualified", "Demo Scheduled", "Proposal Sent", "Negotiation"]

    stage_count = {
        "New": 12,
        "Contacted": 8,
        "Qualified": 6,
        "Demo Scheduled": 5,
        "Proposal Sent": 4,
        "Negotiation": 3
    }

    stage_value = {
        "New": 1850000,
        "Contacted": 2470000,
        "Qualified": 3260000,
        "Demo Scheduled": 3350000,
        "Proposal Sent": 5400000,
        "Negotiation": 4250000
    }

    cols = st.columns(6)

    for col, stage in zip(cols, stage_order):
        with col:
            st.markdown(f"""
            <div class="card">
                <div class="metric-label">{stage.upper()}</div>
                <div class="metric-value">{stage_count[stage]}</div>
                <div class="muted">₹{stage_value[stage]/100000:.1f}L</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Performance Analytics</div>', unsafe_allow_html=True)

    left, right = st.columns(2)

    with left:
        st.markdown("**Lead Priority Distribution**")
        priority = leads["Priority"].value_counts().reindex(["Hot", "Warm", "Cold"]).fillna(0)
        st.bar_chart(priority)

    with right:
        st.markdown("**Pipeline by Deal Stage**")
        chart_df = deals.groupby("Stage")["Amount"].sum()
        st.bar_chart(chart_df)

    st.markdown('<div class="section-title">Recent Activity</div>', unsafe_allow_html=True)

    for _, row in st.session_state.activities.head(6).iterrows():
        st.markdown(f"""
        <div class="activity-box">
            <b>{row["Contact"]}</b> · {row["Company"]}
            <br>
            <span class="muted">◉ {row["Type"]} — {row["Description"]} · {row["Time"]}</span>
        </div>
        """, unsafe_allow_html=True)

# ============================================================
# LEADS
# ============================================================

elif page == "👥 Leads":

    st.markdown('<div class="page-title">Leads</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="page-subtitle">Search, qualify and manage your sales prospects.</div>',
        unsafe_allow_html=True
    )

    leads = st.session_state.leads

    c1, c2, c3, c4 = st.columns([2.2, 1, 1, 1])

    with c1:
        search = st.text_input("Search", placeholder="Name, company or email...")

    with c2:
        priority = st.selectbox("Priority", ["All", "Hot", "Warm", "Cold"])

    with c3:
        status = st.selectbox(
            "Status",
            ["All", "New", "Contacted", "Qualified", "Sales Qualified",
             "Demo Scheduled", "Proposal Sent"]
        )

    with c4:
        industry = st.selectbox(
            "Industry",
            ["All"] + sorted(leads["Industry"].unique().tolist())
        )

    filtered = leads.copy()

    if search:
        mask = (
            filtered["Name"].str.contains(search, case=False, na=False) |
            filtered["Company"].str.contains(search, case=False, na=False) |
            filtered["Email"].str.contains(search, case=False, na=False)
        )
        filtered = filtered[mask]

    if priority != "All":
        filtered = filtered[filtered["Priority"] == priority]

    if status != "All":
        filtered = filtered[filtered["Status"] == status]

    if industry != "All":
        filtered = filtered[filtered["Industry"] == industry]

    st.write("")

    st.dataframe(
        filtered[
            ["Lead ID","Name","Company","Industry","Lead Source",
             "Priority","Score","Status","Last Activity"]
        ],
        use_container_width=True,
        hide_index=True,
        column_config={
            "Score": st.column_config.ProgressColumn(
                "Lead Score",
                min_value=0,
                max_value=100,
                format="%d"
            )
        }
    )

    st.caption(f"Showing {len(filtered)} of {len(leads)} leads")

    st.markdown('<div class="section-title">Lead Details</div>', unsafe_allow_html=True)

    if len(filtered) > 0:
        selected_name = st.selectbox(
            "Select a lead",
            filtered["Name"].tolist()
        )

        selected = filtered[filtered["Name"] == selected_name].iloc[0]

        a, b, c = st.columns(3)

        with a:
            st.markdown(f"""
            <div class="card">
                <div class="metric-label">CONTACT</div>
                <div class="lead-name">{selected["Name"]}</div>
                <div class="muted">{selected["Email"]}</div>
                <div class="muted">{selected["Phone"]}</div>
            </div>
            """, unsafe_allow_html=True)

        with b:
            st.markdown(f"""
            <div class="card">
                <div class="metric-label">COMPANY</div>
                <div class="lead-name">{selected["Company"]}</div>
                <div class="muted">{selected["Industry"]}</div>
                <div class="muted">Source: {selected["Lead Source"]}</div>
            </div>
            """, unsafe_allow_html=True)

        with c:
            st.markdown(f"""
            <div class="card">
                <div class="metric-label">QUALIFICATION</div>
                <div class="lead-name">{selected["Priority"]} · {selected["Score"]}/100</div>
                <div class="muted">Status: {selected["Status"]}</div>
                <div class="muted">Last activity: {selected["Last Activity"]}</div>
            </div>
            """, unsafe_allow_html=True)

# ============================================================
# COMPANIES
# ============================================================

elif page == "🏢 Companies":

    st.markdown('<div class="page-title">Companies</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="page-subtitle">Organizations connected to your CRM pipeline.</div>',
        unsafe_allow_html=True
    )

    leads = st.session_state.leads
    deals = st.session_state.deals

    companies = leads.groupby(
        ["Company","Industry"]
    ).agg(
        Contacts=("Name","count"),
        Avg_Lead_Score=("Score","mean")
    ).reset_index()

    company_deals = deals.groupby("Company").agg(
        Open_Deals=("Deal ID","count"),
        Pipeline_Value=("Amount","sum")
    ).reset_index()

    companies = companies.merge(
        company_deals,
        on="Company",
        how="left"
    )

    companies["Open_Deals"] = companies["Open_Deals"].fillna(0).astype(int)
    companies["Pipeline_Value"] = companies["Pipeline_Value"].fillna(0)

    st.dataframe(
        companies,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Avg_Lead_Score": st.column_config.NumberColumn(
                "Avg Lead Score",
                format="%.0f"
            ),
            "Pipeline_Value": st.column_config.NumberColumn(
                "Pipeline Value",
                format="₹%d"
            )
        }
    )

    st.markdown('<div class="section-title">Company Insights</div>', unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    c1.metric("Companies", len(companies))
    c2.metric("Industries", leads["Industry"].nunique())
    c3.metric("Companies with Deals", int((companies["Open_Deals"] > 0).sum()))

# ============================================================
# DEALS
# ============================================================

elif page == "💼 Deals":

    st.markdown('<div class="page-title">Deals</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="page-subtitle">Track opportunities, stages and expected revenue.</div>',
        unsafe_allow_html=True
    )

    deals = st.session_state.deals

    total = deals["Amount"].sum()
    average = deals["Amount"].mean()
    largest = deals["Amount"].max()

    c1, c2, c3 = st.columns(3)
    c1.metric("Open Deals", len(deals))
    c2.metric("Pipeline Value", f"₹{total/10000000:.2f} Cr")
    c3.metric("Largest Deal", f"₹{largest/100000:.1f}L")

    st.write("")

    deal_search = st.text_input(
        "Search deals",
        placeholder="Search deal, company or contact..."
    )

    filtered = deals.copy()

    if deal_search:
        mask = (
            filtered["Deal"].str.contains(deal_search, case=False, na=False) |
            filtered["Company"].str.contains(deal_search, case=False, na=False) |
            filtered["Contact"].str.contains(deal_search, case=False, na=False)
        )
        filtered = filtered[mask]

    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Amount": st.column_config.NumberColumn(
                "Deal Amount",
                format="₹%d"
            )
        }
    )

    st.markdown('<div class="section-title">Deal Stage Distribution</div>', unsafe_allow_html=True)

    distribution = deals.groupby("Stage")["Amount"].sum()
    st.bar_chart(distribution)

# ============================================================
# ACTIVITIES
# ============================================================

elif page == "📅 Activities":

    st.markdown('<div class="page-title">Activities</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="page-subtitle">Calls, emails, meetings and follow-ups in one place.</div>',
        unsafe_allow_html=True
    )

    activities = st.session_state.activities

    c1, c2, c3 = st.columns(3)
    c1.metric("Total Activities", len(activities))
    c2.metric("Calls", int((activities["Type"] == "Call").sum()))
    c3.metric("Meetings", int((activities["Type"] == "Meeting").sum()))

    st.write("")

    st.dataframe(
        activities,
        use_container_width=True,
        hide_index=True
    )

    st.markdown('<div class="section-title">Upcoming Follow-ups</div>', unsafe_allow_html=True)

    followups = [
        ("Aarav Mehta","CloudNova Technologies","Tomorrow","Discuss enterprise proposal"),
        ("Riya Kapoor","FinEdge Solutions","02 Sep 2026","Negotiation follow-up"),
        ("Kabir Singh","UrbanCart Retail","04 Sep 2026","Product demonstration"),
        ("Rahul Menon","AeroLink Systems","05 Sep 2026","Commercial discussion"),
        ("Yash Agarwal","FinTrust Capital","06 Sep 2026","Contract discussion"),
        ("Aisha Khan","CyberShield Technologies","07 Sep 2026","Enterprise proposal review"),
        ("Divya Menon","EduCore Systems","08 Sep 2026","Proposal approval discussion"),
        ("Harsh Vardhan","FleetPro Logistics","09 Sep 2026","Operations demo follow-up"),
    ]

    for person, company, when, note in followups:
        st.markdown(f"""
        <div class="activity-box">
            <b>{person}</b> · {company}
            <br>
            <span class="muted">📅 {when} · {note}</span>
        </div>
        """, unsafe_allow_html=True)

# ============================================================
# ADD LEAD
# ============================================================

elif page == "➕ Add Lead":

    st.markdown('<div class="page-title">Create New Lead</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="page-subtitle">Create a prospect record and add it to the sales pipeline.</div>',
        unsafe_allow_html=True
    )

    with st.form("create_lead"):

        st.markdown("### Contact Information")

        c1, c2 = st.columns(2)

        with c1:
            name = st.text_input("Full Name *")
            email = st.text_input("Work Email *")
            company = st.text_input("Company *")
            phone = st.text_input("Phone")

        with c2:
            industry = st.selectbox(
                "Industry",
                [
                    "Technology","SaaS","FinTech","Healthcare","Education",
                    "Retail","Manufacturing","Cybersecurity","Logistics",
                    "Finance","Marketing","Other"
                ]
            )

            source = st.selectbox(
                "Lead Source",
                [
                    "Website","LinkedIn","Referral","Email Campaign",
                    "Advertisement","Webinar","Cold Call"
                ]
            )

            priority = st.selectbox(
                "Priority",
                ["Hot","Warm","Cold"]
            )

            score = st.slider(
                "Lead Score",
                0, 100, 60
            )

        notes = st.text_area(
            "Sales Notes",
            placeholder="Customer requirement, budget, timeline, next step..."
        )

        submitted = st.form_submit_button(
            "Create Lead",
            type="primary",
            use_container_width=True
        )

        if submitted:

            if not name.strip() or not email.strip() or not company.strip():
                st.error("Please fill Name, Work Email and Company.")
            else:
                next_number = 1000 + len(st.session_state.leads) + 1

                new_row = pd.DataFrame([{
                    "Lead ID": f"L-{next_number}",
                    "Name": name.strip(),
                    "Company": company.strip(),
                    "Email": email.strip(),
                    "Phone": phone.strip(),
                    "Industry": industry,
                    "Lead Source": source,
                    "Priority": priority,
                    "Score": score,
                    "Status": "New",
                    "Last Activity": date.today().isoformat()
                }])

                st.session_state.leads = pd.concat(
                    [st.session_state.leads, new_row],
                    ignore_index=True
                )

                st.success(f"Lead {name} was created successfully. 🎉")
                st.balloons()

# ============================================================
# REPORTS
# ============================================================

elif page == "📈 Reports":

    st.markdown('<div class="page-title">Reports & Analytics</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="page-subtitle">Understand lead sources, industries and sales performance.</div>',
        unsafe_allow_html=True
    )

    leads = st.session_state.leads
    deals = st.session_state.deals

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Leads", len(leads))
    c2.metric("Qualified Leads", int(leads["Status"].isin(["Qualified","Sales Qualified"]).sum()))
    c3.metric("Hot Lead %", f"{(leads['Priority'].eq('Hot').mean()*100):.1f}%")
    c4.metric("Pipeline", f"₹{deals['Amount'].sum()/10000000:.2f} Cr")

    st.markdown('<div class="section-title">Lead Sources</div>', unsafe_allow_html=True)
    source_data = leads["Lead Source"].value_counts()
    st.bar_chart(source_data)

    st.markdown('<div class="section-title">Industry Distribution</div>', unsafe_allow_html=True)
    industry_data = leads["Industry"].value_counts()
    st.bar_chart(industry_data)

    st.markdown('<div class="section-title">Lead Score Summary</div>', unsafe_allow_html=True)

    score_summary = pd.DataFrame({
        "Metric": ["Minimum","Average","Maximum"],
        "Score": [
            int(leads["Score"].min()),
            round(leads["Score"].mean(), 1),
            int(leads["Score"].max())
        ]
    })

    st.dataframe(
        score_summary,
        use_container_width=True,
        hide_index=True
    )

# ============================================================
# FOOTER
# ============================================================

st.markdown(
    '<div class="footer">Nexora CRM · Streamlit Portfolio Project · All customer data is fictional demo data</div>',
    unsafe_allow_html=True
)
