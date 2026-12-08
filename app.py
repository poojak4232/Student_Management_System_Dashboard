
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

from database import (
    create_table,
    get_students,
    add_student,
    update_student,
    delete_student
)

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Student Management System",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background: #F3F6FF !important;
    color: #263B65 !important;
}

header[data-testid="stHeader"] {
    background: #F3F6FF !important;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

h1, h2, h3, h4 {
    color: #263B65 !important;
    font-weight: 850 !important;
}

[data-testid="stWidgetLabel"] p {
    color: #263B65 !important;
    font-weight: 800 !important;
    font-size: 15px !important;
}

.stApp input:not([type="checkbox"]):not([type="radio"]) {
    background-color: #EAF0FF !important;
    color: #263B65 !important;
    border: 1.5px solid #C5D4F5 !important;
    border-radius: 10px !important;
    box-shadow: none !important;
    min-height: 44px !important;
    color-scheme: light !important;
    font-weight: 600 !important;
}

.stApp input::placeholder {
    color: #71829E !important;
    opacity: 1 !important;
}

.stApp input:focus {
    border: 2px solid #668DFF !important;
    box-shadow: 0 0 0 2px #DCE6FF !important;
    outline: none !important;
}

.stApp [data-testid="stSelectbox"] [data-baseweb="select"] {
    background-color: #EAF0FF !important;
    border-radius: 10px !important;
}

.stApp [data-testid="stSelectbox"] [data-baseweb="select"] > div {
    background: #EAF0FF !important;
    border: 1.5px solid #C5D4F5 !important;
    border-radius: 10px !important;
    min-height: 45px !important;
    box-shadow: none !important;
}

.stApp [data-testid="stSelectbox"] [role="combobox"] {
    color: #263B65 !important;
    font-weight: 700 !important;
}

.stApp [data-testid="stSelectbox"] svg {
    color: #263B65 !important;
    fill: #263B65 !important;
}

div[data-baseweb="popover"],
div[data-baseweb="menu"],
ul[role="listbox"] {
    background-color: #EAF0FF !important;
}

li[role="option"],
div[role="option"] {
    background-color: #EAF0FF !important;
    color: #263B65 !important;
    font-weight: 650 !important;
}

li[role="option"]:hover,
div[role="option"]:hover {
    background-color: #D5E2FF !important;
}

.stApp [data-testid="stDateInput"] input {
    background-color: #EAF0FF !important;
    color: #263B65 !important;
    border: 1.5px solid #C5D4F5 !important;
    border-radius: 10px !important;
}

[data-testid="stForm"] {
    background: linear-gradient(
        120deg,
        #EEF1FF,
        #F2EDFF,
        #ECF9F5
    ) !important;
    border: 1px solid #D7E1F5 !important;
    border-radius: 16px !important;
    padding: 25px !important;
}

.stButton button,
.stFormSubmitButton button,
.stDownloadButton button {
    background: linear-gradient(
        100deg,
        #668DFF,
        #8A78E8
    ) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 800 !important;
    min-height: 43px !important;
}

.stButton button:hover,
.stFormSubmitButton button:hover {
    background: #486EDB !important;
    color: white !important;
}

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #E7EEFF,
        #F0EBFF,
        #E6F5F2
    ) !important;
    border-right: 2px solid #D6DFF3;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #263B65 !important;
    font-weight: 900 !important;
}

[data-testid="stSidebar"] p {
    color: #344B78 !important;
    font-weight: 700 !important;
}

[data-testid="stMetric"] {
    background: linear-gradient(
        135deg,
        #FFFFFF,
        #EEF3FF
    ) !important;
    border: 1px solid #DCE5F5;
    border-radius: 15px;
    padding: 18px;
}

[data-testid="stMetricLabel"] {
    color: #627492 !important;
    font-weight: 750 !important;
}

[data-testid="stMetricValue"] {
    color: #263B65 !important;
    font-weight: 900 !important;
}

.info-card {
    background: linear-gradient(
        120deg,
        #E8EFFF,
        #F0EAFE
    );
    border: 1px solid #D7DFF5;
    border-radius: 14px;
    padding: 20px;
}

[data-testid="stDataFrame"] {
    border: 1px solid #D7E1F5;
    border-radius: 12px;
}

hr {
    border-color: #D9E2F2 !important;
}

.footer {
    text-align: center;
    color: #71809B;
    padding: 15px;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# DATABASE INITIALIZATION
# ==========================================

try:
    create_table()
    df = get_students()

except Exception as e:
    st.error("Database Connection Failed")
    st.code(str(e))
    st.stop()


# ==========================================
# HELPER FUNCTIONS
# ==========================================

def load_data():
    return get_students()


def valid_email(email):
    email = email.strip()

    return (
        "@" in email
        and "." in email.split("@")[-1]
        and " " not in email
    )


def validate_age(age):
    try:
        age = int(age.strip())

        if 1 <= age <= 100:
            return age

        return None

    except (ValueError, AttributeError):
        return None


def validate_date(date_text):
    try:
        return datetime.strptime(
            date_text.strip(),
            "%d/%m/%Y"
        ).date()

    except ValueError:
        return None


def format_date(value):
    return pd.to_datetime(value).strftime("%d/%m/%Y")


def empty_message():
    st.info(
        "No student records available. "
        "Please add your first student."
    )


def footer():
    st.markdown("---")

    st.markdown("""
    <div class="footer">
        <b>Student Management System</b><br>
        Python | Streamlit | MySQL | Pandas | Matplotlib
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("# 🎓 Student Hub")

    st.caption("SMART STUDENT MANAGEMENT")

    st.markdown("---")

    st.markdown("### 📌 MAIN MENU")

    page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "Add Student",
            "View Students",
            "Update Student",
            "Delete Student",
            "Analytics"
        ],
        label_visibility="collapsed"
    )

    st.markdown("---")

    st.markdown("### 🗄️ DATABASE STATUS")

    st.markdown("""
    <div style="
        background:#D9F5EA;
        border:1px solid #A7DFC9;
        border-radius:12px;
        padding:15px;
    ">
        <b style="color:#176B50;">
            ● DATABASE CONNECTED
        </b>
        <br><br>
        <span style="color:#176B50;">
            MySQL Server<br>
            Student Management
        </span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.caption("Built with Python & Streamlit")


# ==========================================
# MAIN HEADER
# ==========================================

st.markdown(
    "<h1>🎓 Student Management System</h1>",
    unsafe_allow_html=True
)

st.markdown("""
<p style="color:#667A9B;font-size:15px;">
Manage student records, monitor admissions
and explore educational insights.
</p>
""", unsafe_allow_html=True)

st.markdown("---")


# ==========================================
# DASHBOARD
# ==========================================

if page == "Dashboard":

    df = load_data()

    st.subheader("📊 Dashboard Overview")

    total = len(df)

    courses = df["course"].nunique() if total else 0
    male = (df["gender"] == "Male").sum() if total else 0
    female = (df["gender"] == "Female").sum() if total else 0

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("👨‍🎓 Total Students", total)
    c2.metric("📚 Total Courses", courses)
    c3.metric("👨 Male Students", male)
    c4.metric("👩 Female Students", female)

    st.markdown("---")

    st.subheader("📈 Student Insights")

    if not df.empty:

        col1, col2 = st.columns(2)

        with col1:

            st.markdown("#### 📚 Course Distribution")

            fig, ax = plt.subplots(figsize=(7, 4))

            df["course"].value_counts().plot(
                kind="bar",
                ax=ax,
                color="#668DFF"
            )

            ax.set_xlabel("Course")
            ax.set_ylabel("Students")
            ax.set_title("Students by Course")

            fig.patch.set_facecolor("#EEF3FF")

            plt.xticks(rotation=25, ha="right")
            plt.tight_layout()

            st.pyplot(fig)
            plt.close(fig)

        with col2:

            st.markdown("#### 👥 Gender Distribution")

            gender_data = df["gender"].value_counts()

            fig, ax = plt.subplots(figsize=(7, 4))

            ax.pie(
                gender_data,
                labels=gender_data.index,
                autopct="%1.1f%%",
                startangle=90,
                colors=[
                    "#668DFF",
                    "#A78BFA",
                    "#45BFA3"
                ]
            )

            ax.set_title("Gender Distribution")

            fig.patch.set_facecolor("#EEF3FF")

            plt.tight_layout()

            st.pyplot(fig)
            plt.close(fig)

        st.markdown("---")

        st.subheader("🆕 Recent Admissions")

        st.dataframe(
            df.head(5),
            use_container_width=True,
            hide_index=True
        )

    else:
        empty_message()


# ==========================================
# ADD STUDENT
# ==========================================

elif page == "Add Student":

    st.subheader("➕ Add New Student")

    st.write(
        "Enter student information to register a new student."
    )

    with st.form("add_student_form", clear_on_submit=True):

        col1, col2 = st.columns(2)

        with col1:

            name = st.text_input(
                "Student Name *",
                placeholder="Enter full name"
            )

            email = st.text_input(
                "Email Address *",
                placeholder="example@gmail.com"
            )

            gender = st.selectbox(
                "Gender *",
                ["Male", "Female", "Other"],
                index=None,
                placeholder="Select gender"
            )

            age = st.text_input(
                "Age *",
                placeholder="Enter age",
                max_chars=3
            )

        with col2:

            course = st.selectbox(
                "Course *",
                [
                    "Data Analytics",
                    "Python",
                    "Computer Science",
                    "Business Analytics",
                    "Artificial Intelligence",
                    "Information Technology"
                ],
                index=None,
                placeholder="Select course"
            )

            city = st.text_input(
                "City *",
                placeholder="Enter city"
            )

            admission_date = st.text_input(
                "Admission Date *",
                placeholder="DD/MM/YYYY"
            )

        st.markdown("---")

        submitted = st.form_submit_button(
            "➕ Register Student",
            use_container_width=True
        )

        if submitted:

            age_value = validate_age(age)

            if not name.strip():
                st.error("Please enter student name.")

            elif not valid_email(email):
                st.error("Please enter a valid email address.")

            elif gender is None:
                st.error("Please select gender.")

            elif age_value is None:
                st.error("Please enter a valid age between 1 and 100.")

            elif course is None:
                st.error("Please select course.")

            elif not city.strip():
                st.error("Please enter city.")

            elif not admission_date.strip():
                st.error("Please enter admission date.")

            else:

                parsed_date = validate_date(admission_date)

                if parsed_date is None:

                    st.error("Invalid date! Use DD/MM/YYYY.")

                else:

                    try:

                        add_student(
                            name.strip(),
                            email.strip(),
                            gender,
                            age_value,
                            course,
                            city.strip(),
                            parsed_date
                        )

                        st.success(
                            "Student registered successfully!"
                        )

                        st.rerun()

                    except Exception as e:
                        st.error(f"Registration failed: {e}")


# ==========================================
# VIEW STUDENTS
# ==========================================

elif page == "View Students":

    st.subheader("👨‍🎓 Student Records")

    df = load_data()

    if not df.empty:

        col1, col2 = st.columns(2)

        with col1:

            search = st.text_input(
                "🔍 Search Student",
                placeholder="Search name or email"
            )

        with col2:

            course_options = (
                ["All Courses"]
                + sorted(df["course"].dropna().unique().tolist())
            )

            selected_course = st.selectbox(
                "Filter by Course",
                course_options
            )

        filtered = df.copy()

        # SEARCH FILTER

        if search:

            filtered = filtered[
                filtered["name"].astype(str).str.contains(
                    search,
                    case=False,
                    na=False
                )
                |
                filtered["email"].astype(str).str.contains(
                    search,
                    case=False,
                    na=False
                )
            ]

        # COURSE FILTER

        if selected_course != "All Courses":

            filtered = filtered[
                filtered["course"] == selected_course
            ]

        st.markdown("---")

        st.metric("Matching Records", len(filtered))

        # ==================================
        # REMOVE UNWANTED COLUMNS
        # ==================================

        unwanted_columns = [
            "department",
            "enrollment_date"
        ]

        display_df = filtered.drop(
            columns=unwanted_columns,
            errors="ignore"
        )

        # ==================================
        # DISPLAY ONLY REQUIRED COLUMNS
        # ==================================

        required_columns = [
            "student_id",
            "name",
            "email",
            "gender",
            "course",
            "age",
            "city",
            "admission_date"
        ]

        # Keep only columns that actually exist.
        # This prevents errors if the database schema differs.

        available_columns = [
            column
            for column in required_columns
            if column in display_df.columns
        ]

        display_df = display_df[available_columns]

        # SHOW STUDENT TABLE

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True
        )

        # ==================================
        # DOWNLOAD CLEAN CSV
        # ==================================

        csv = display_df.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="⬇️ Download CSV",
            data=csv,
            file_name="student_records.csv",
            mime="text/csv"
        )

    else:
        empty_message()


# ==========================================
# UPDATE STUDENT
# ==========================================

elif page == "Update Student":

    st.subheader("✏️ Update Student Details")

    df = load_data()

    if not df.empty:

        student_id = st.selectbox(
            "Select Student ID",
            df["student_id"].tolist()
        )

        student = df[
            df["student_id"] == student_id
        ].iloc[0]

        with st.form("update_student_form"):

            col1, col2 = st.columns(2)

            with col1:

                name = st.text_input(
                    "Student Name",
                    value=str(student["name"])
                )

                email = st.text_input(
                    "Email Address",
                    value=str(student["email"])
                )

                gender_options = [
                    "Male",
                    "Female",
                    "Other"
                ]

                current_gender = student["gender"]

                if current_gender not in gender_options:
                    current_gender = "Other"

                gender = st.selectbox(
                    "Gender",
                    gender_options,
                    index=gender_options.index(current_gender)
                )

                age = st.text_input(
                    "Age",
                    value=str(student["age"]),
                    max_chars=3
                )

            with col2:

                course_options = [
                    "Data Analytics",
                    "Python",
                    "Computer Science",
                    "Business Analytics",
                    "Artificial Intelligence",
                    "Information Technology"
                ]

                current_course = student["course"]

                if current_course not in course_options:
                    course_options.append(current_course)

                course = st.selectbox(
                    "Course",
                    course_options,
                    index=course_options.index(current_course)
                )

                city = st.text_input(
                    "City",
                    value=str(student["city"])
                )

                admission_date = st.text_input(
                    "Admission Date",
                    value=format_date(student["admission_date"])
                )

            st.markdown("---")

            updated = st.form_submit_button(
                "💾 Save Changes",
                use_container_width=True
            )

            if updated:

                age_value = validate_age(age)
                parsed_date = validate_date(admission_date)

                if not name.strip() or not city.strip():
                    st.error("Please fill all required fields.")

                elif not valid_email(email):
                    st.error("Please enter a valid email.")

                elif age_value is None:
                    st.error("Please enter a valid age between 1 and 100.")

                elif parsed_date is None:
                    st.error("Use DD/MM/YYYY for admission date.")

                else:

                    try:

                        update_student(
                            student_id,
                            name.strip(),
                            email.strip(),
                            gender,
                            age_value,
                            course,
                            city.strip(),
                            parsed_date
                        )

                        st.success("Student updated successfully!")

                        st.rerun()

                    except Exception as e:
                        st.error(f"Update failed: {e}")

    else:
        empty_message()


# ==========================================
# DELETE STUDENT
# ==========================================

elif page == "Delete Student":

    st.subheader("🗑️ Delete Student Record")

    df = load_data()

    if not df.empty:

        student_id = st.selectbox(
            "Select Student ID",
            df["student_id"].tolist()
        )

        student = df[
            df["student_id"] == student_id
        ].iloc[0]

        st.markdown("""
        <div class="info-card">
            <h3>Selected Student</h3>
        </div>
        """, unsafe_allow_html=True)

        st.write("**Name:**", student["name"])
        st.write("**Email:**", student["email"])
        st.write("**Course:**", student["course"])

        confirm = st.checkbox(
            "I confirm that I want to delete this student."
        )

        if st.button(
            "🗑️ Delete Student",
            use_container_width=True
        ):

            if confirm:

                try:

                    delete_student(student_id)

                    st.success("Student deleted successfully!")

                    st.rerun()

                except Exception as e:
                    st.error(f"Delete failed: {e}")

            else:
                st.warning("Please confirm before deleting.")

    else:
        empty_message()


# ==========================================
# ANALYTICS
# ==========================================

elif page == "Analytics":

    st.subheader("📊 Student Analytics")

    df = load_data()

    if not df.empty:

        courses = (
            ["All Courses"]
            + sorted(df["course"].dropna().unique().tolist())
        )

        selected_course = st.selectbox(
            "Select Course for Analysis",
            courses
        )

        analysis_df = df.copy()

        if selected_course != "All Courses":

            analysis_df = analysis_df[
                analysis_df["course"] == selected_course
            ]

        st.markdown("---")

        col1, col2 = st.columns(2)

        with col1:

            st.markdown("#### 🎂 Age Distribution")

            fig, ax = plt.subplots(figsize=(7, 4))

            ax.hist(
                analysis_df["age"].dropna(),
                bins=10,
                color="#A78BFA",
                edgecolor="white"
            )

            ax.set_xlabel("Age")
            ax.set_ylabel("Students")
            ax.set_title("Student Age Analysis")

            fig.patch.set_facecolor("#EEF3FF")

            plt.tight_layout()

            st.pyplot(fig)
            plt.close(fig)

        with col2:

            st.markdown("#### 🏙️ City Distribution")

            city_data = (
                analysis_df["city"]
                .value_counts()
                .head(10)
            )

            fig, ax = plt.subplots(figsize=(7, 4))

            city_data.plot(
                kind="bar",
                ax=ax,
                color="#45BFA3"
            )

            ax.set_xlabel("City")
            ax.set_ylabel("Students")
            ax.set_title("Top 10 Cities")

            fig.patch.set_facecolor("#EEF3FF")

            plt.xticks(rotation=30, ha="right")
            plt.tight_layout()

            st.pyplot(fig)
            plt.close(fig)

        st.markdown("---")

        st.markdown("#### 📅 Monthly Admissions")

        monthly_df = analysis_df.copy()

        monthly_df["admission_date"] = pd.to_datetime(
            monthly_df["admission_date"]
        )

        monthly_data = (
            monthly_df.groupby(
                monthly_df["admission_date"].dt.to_period("M")
            )
            .size()
            .sort_index()
        )

        fig, ax = plt.subplots(figsize=(11, 4))

        ax.plot(
            monthly_data.index.astype(str),
            monthly_data.values,
            marker="o",
            markersize=8,
            linewidth=2.5,
            color="#668DFF"
        )

        ax.set_xlabel("Admission Month")
        ax.set_ylabel("Students")
        ax.set_title("Monthly Admission Trends")

        fig.patch.set_facecolor("#EEF3FF")

        plt.xticks(rotation=30, ha="right")
        plt.tight_layout()

        st.pyplot(fig)
        plt.close(fig)

        st.markdown("---")

        st.markdown("#### 📚 Course-wise Summary")

        summary = (
            analysis_df.groupby("course")
            .agg(
                Total_Students=("student_id", "count"),
                Average_Age=("age", "mean")
            )
            .reset_index()
        )

        summary["Average_Age"] = (
            summary["Average_Age"].round(1)
        )

        st.dataframe(
            summary,
            use_container_width=True,
            hide_index=True
        )

    else:
        empty_message()


# ==========================================
# FOOTER
# ==========================================

footer()
