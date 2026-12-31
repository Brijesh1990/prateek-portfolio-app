
import streamlit as st
import pandas as pd
import plotly.express as px

# -------------------------------
# PAGE CONFIGURATION
# -------------------------------
st.set_page_config(
    page_title="Prateek | Data Analytics Portfolio",
    page_icon="📊",
    layout="wide"
)

# -------------------------------
# CUSTOM CSS
# -------------------------------
st.markdown("""
<style>
.stApp {
    background-color: #0B1120;
    color: white;
}
[data-testid="stMetric"] {
    background: #172338;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #263B58;
}
h1, h2, h3 {
    color: #55C8FF;
}
.profile {
    background: linear-gradient(120deg,#162B46,#203E5C);
    padding: 25px;
    border-radius: 15px;
}
</style>
""", unsafe_allow_html=True)

# -------------------------------
# SIDEBAR
# -------------------------------
st.sidebar.title("🚀 PRATEEK")
st.sidebar.caption("Data Analytics Portfolio")

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "📊 Analytics Dashboard",
        "💼 My Projects",
        "🛠️ Skills",
        "📩 Contact"
    ]
)

# -------------------------------
# HOME PAGE
# -------------------------------
if page == "🏠 Home":

    st.title("👋 Hello, I'm Prateek")
    st.subheader("Data Analyst | Business Intelligence | Python")

    st.markdown("""
    <div class="profile">
        <h2>Welcome to My Portfolio 🚀</h2>
        <p>
        I am passionate about transforming raw data into
        meaningful business insights using data analytics,
        visualization and business intelligence tools.
        </p>
        <p>
        My goal is to turn complex datasets into clear,
        actionable decisions.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    st.header("📈 My Analytics Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Revenue", "₹4,50,000")
    col2.metric("Projects", "05")
    col3.metric("Analytics Tools", "06")
    col4.metric("Experience", "Add Years")

    st.divider()

    st.header("🎯 Career Objective")

    st.write("""
    To build a successful career in Data Analytics by using
    Python, SQL, Excel and Power BI to solve real-world
    business problems and generate valuable insights.
    """)

# -------------------------------
# ANALYTICS DASHBOARD
# -------------------------------
elif page == "📊 Analytics Dashboard":

    st.title("📊 Business Intelligence Dashboard")
    st.caption("Interactive Data Analytics & Performance Overview")

    # Demo data - replace with actual business data
    df = pd.DataFrame({
        "Month": [
            "Jan", "Feb", "Mar", "Apr",
            "May", "Jun", "Jul", "Aug"
        ],
        "Revenue": [
            35000, 42000, 38000, 55000,
            48000, 62000, 75000, 95000
        ],
        "Profit": [
            8000, 12000, 9000, 15000,
            13000, 18000, 22000, 28000
        ],
        "Orders": [
            120, 145, 135, 180,
            165, 210, 250, 310
        ]
    })

    # KPI metrics
    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Revenue", "₹4,50,000")
    c2.metric("Total Profit", "₹1,23,000")
    c3.metric("Total Orders", "1,515")
    c4.metric("Profit Margin", "27.33%")

    st.divider()

    # Revenue chart
    st.subheader("📈 Monthly Revenue Analysis")

    fig = px.line(
        df,
        x="Month",
        y="Revenue",
        markers=True,
        title="Monthly Revenue Trend",
        template="plotly_dark"
    )

    fig.update_traces(
        line_color="#00D4FF",
        line_width=3
    )

    st.plotly_chart(fig, use_container_width=True)

    # Two-column charts
    left, right = st.columns(2)

    with left:
        st.subheader("💰 Profit Analysis")

        profit_chart = px.bar(
            df,
            x="Month",
            y="Profit",
            color="Profit",
            template="plotly_dark"
        )

        st.plotly_chart(
            profit_chart,
            use_container_width=True
        )

    with right:
        st.subheader("🛒 Order Analysis")

        order_chart = px.area(
            df,
            x="Month",
            y="Orders",
            template="plotly_dark"
        )

        st.plotly_chart(
            order_chart,
            use_container_width=True
        )

    # Data table
    st.subheader("📋 Business Data Table")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    # Download report
    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇️ Download Analytics Report",
        csv,
        "prateek_analytics_report.csv",
        "text/csv"
    )

# -------------------------------
# PROJECTS
# -------------------------------
elif page == "💼 My Projects":

    st.title("💼 My Data Analytics Projects")

    projects = [
        (
            "01. Sales Analytics Dashboard",
            "Python, Power BI, Excel",
            "Analyzed sales performance, revenue trends "
            "and business KPIs."
        ),
        (
            "02. Customer Analysis",
            "Python, Pandas, SQL",
            "Explored customer behavior and purchasing patterns."
        ),
        (
            "03. Financial Dashboard",
            "Excel, Power BI",
            "Created financial reporting and profitability analysis."
        ),
        (
            "04. Data Cleaning Project",
            "Python, Pandas",
            "Cleaned and transformed raw datasets for analysis."
        )
    ]

    for name, tools, description in projects:
        with st.container(border=True):
            st.subheader(name)
            st.caption("Tools: " + tools)
            st.write(description)

# -------------------------------
# SKILLS
# -------------------------------
elif page == "🛠️ Skills":

    st.title("🛠️ Technical Skills")

    skills = {
        "Python": 85,
        "SQL": 80,
        "Microsoft Excel": 90,
        "Power BI": 85,
        "Data Visualization": 80,
        "Statistics": 70
    }

    for skill, level in skills.items():
        st.write(f"**{skill}**")
        st.progress(level)

    st.subheader("Tools & Technologies")

    st.markdown("""
    - 🐍 Python
    - 🗄️ SQL
    - 📊 Power BI
    - 📗 Microsoft Excel
    - 🐼 Pandas & NumPy
    - 📈 Plotly & Matplotlib
    - 📓 Jupyter Notebook
    - 🧮 Statistics & Data Analysis
    """)

# -------------------------------
# CONTACT
# -------------------------------
elif page == "📩 Contact":

    st.title("📩 Let's Connect")

    st.write("""
    I am interested in Data Analytics opportunities,
    internships, projects and professional networking.
    """)

    st.text_input("Your Name")
    st.text_input("Your Email")
    st.text_area("Your Message")

    if st.button("Send Message 🚀"):
        st.info(
            "Connect an email service to enable message delivery."
        )

    st.divider()

    st.write("📧 Email: your-email@example.com")
    st.write("🔗 LinkedIn: Add your LinkedIn profile")
    st.write("💻 GitHub: Add your GitHub profile")

# -------------------------------
# FOOTER
# -------------------------------
st.sidebar.divider()
st.sidebar.caption("© 2026 Prateek | Data Analytics Portfolio")
st.sidebar.caption("Built with Python & Streamlit 🚀")
