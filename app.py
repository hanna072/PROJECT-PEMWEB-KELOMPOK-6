
import streamlit as st
import pandas as pd
import plotly.express as px

from modules.api import get_books


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="World Book Insight",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# 2. COLOR PALETTE & CUSTOM CSS
# ==========================================

IVORY = "#F5F3EE"
NAVY = "#243B53"
ORANGE = "#D98B45"
WHITE = "#FFFFFF"
MUTED = "#718096"

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #F5F3EE;
    color: #243B53;
}

/* Main content spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* General text */
h1, h2, h3, h4, p, label {
    color: #243B53;
}

/* SEARCH INPUT FIX */
div[data-baseweb="input"] {
    background-color: #FFFFFF !important;
    border-radius: 10px !important;
}

div[data-baseweb="input"] input {
    color: #243B53 !important;
    -webkit-text-fill-color: #243B53 !important;
    background-color: #FFFFFF !important;
    caret-color: #D98B45 !important;
}

div[data-baseweb="input"] input::placeholder {
    color: #718096 !important;
    -webkit-text-fill-color: #718096 !important;
    opacity: 1 !important;
}

/* Selectbox */
div[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    color: #243B53 !important;
}

div[data-baseweb="select"] span {
    color: #243B53 !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #243B53;
}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3,
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] span {
    color: #FFFFFF;
}

/* Hero section */
.hero {
    background: #243B53;
    padding: 35px;
    border-radius: 18px;
    margin-bottom: 25px;
}

.hero h1 {
    color: #FFFFFF;
    font-size: 38px;
    font-weight: 800;
    margin-bottom: 8px;
}

.hero p {
    color: #E8EDF2;
    font-size: 15px;
    margin-bottom: 0;
}

/* KPI cards */
.metric-card {
    background: #FFFFFF;
    padding: 22px;
    border-radius: 15px;
    border-left: 5px solid #D98B45;
    box-shadow: 0 3px 12px rgba(36,59,83,0.06);
    min-height: 115px;
}

.metric-label {
    color: #718096;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1px;
}

.metric-value {
    color: #243B53;
    font-size: 30px;
    font-weight: 800;
    margin-top: 8px;
}

/* Section title */
.section-title {
    color: #243B53;
    font-size: 23px;
    font-weight: 800;
    margin-top: 25px;
    margin-bottom: 5px;
}

.section-subtitle {
    color: #718096;
    font-size: 13px;
    margin-bottom: 18px;
}

/* Book cards */
.book-title {
    color: #243B53;
    font-size: 15px;
    font-weight: 800;
    line-height: 1.4;
}

.book-author {
    color: #718096;
    font-size: 12px;
}

.book-info {
    color: #243B53;
    font-size: 12px;
    line-height: 1.7;
}

/* Buttons */
.stButton > button {
    background-color: #243B53;
    color: #FFFFFF;
    border: none;
    border-radius: 9px;
}

.stButton > button:hover {
    background-color: #D98B45;
    color: #FFFFFF;
}

/* Dataframe */
div[data-testid="stDataFrame"] {
    border-radius: 12px;
}

/* Footer */
.footer {
    text-align: center;
    color: #718096;
    font-size: 12px;
    padding: 25px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("# 📚 WORLD BOOK")
    st.markdown("### INSIGHT DASHBOARD")

    st.markdown("---")

    st.markdown("#### SEARCH BOOKS")

    keyword = st.text_input(
        "Enter book keyword",
        value="fiction",
        placeholder="Example: psychology"
    )

    sort_option = st.selectbox(
        "Sort by",
        ["Relevance", "Newest"]
    )

    max_results = st.slider(
        "Number of books",
        min_value=10,
        max_value=40,
        value=40,
        step=10
    )

    st.markdown("---")

    st.markdown("#### ABOUT THIS PROJECT")

    st.write(
        "Explore book collections from different "
        "subjects and discover insights through data."
    )

    st.markdown("---")

    st.caption("Data source: Google Books API")
    st.caption("Developed with Python & Streamlit")


# ==========================================
# 4. HERO HEADER
# ==========================================

st.markdown("""
<div class="hero">
    <p>GLOBAL BOOK DISCOVERY & ANALYTICS</p>
    <h1>WORLD BOOK INSIGHT</h1>
    <p>
        Discover books, explore literary collections,
        and uncover insights from global book data.
    </p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# 5. FETCH DATA FROM GOOGLE BOOKS API
# ==========================================

if not keyword.strip():

    st.warning("Please enter a book keyword.")

    st.stop()


try:

    if "GOOGLE_BOOKS_API_KEY" not in st.secrets:
        st.error(
            "API Key not found. Please check your "
            ".streamlit/secrets.toml file."
        )
        st.stop()

    with st.spinner("Discovering books from Google Books..."):

        order = (
            "newest"
            if sort_option == "Newest"
            else "relevance"
        )

        df, total_items = get_books(
            keyword=keyword.strip(),
            max_results=max_results,
            order=order
        )

except Exception as e:

    st.error(
        "Unable to retrieve book data. "
        "Please check your API configuration or internet connection."
    )

    with st.expander("Technical error details"):
        st.exception(e)

    st.stop()


if df.empty:

    st.warning(
        f"No books found for keyword: {keyword}"
    )

    st.stop()


# ==========================================
# 6. DATA CLEANING
# ==========================================

df["rating"] = pd.to_numeric(
    df["rating"],
    errors="coerce"
)

df["pages"] = pd.to_numeric(
    df["pages"],
    errors="coerce"
).fillna(0)

df["rating_count"] = pd.to_numeric(
    df["rating_count"],
    errors="coerce"
).fillna(0)

df["published_year"] = pd.to_numeric(
    df["published_date"].astype(str).str.extract(
        r"(\d{4})"
    )[0],
    errors="coerce"
)

df["category"] = df["categories"].apply(
    lambda x: x[0] if isinstance(x, list) and x else "Uncategorized"
)

df["title"] = df["title"].fillna("Unknown")
df["authors"] = df["authors"].fillna("Unknown")
df["publisher"] = df["publisher"].fillna("Unknown")

df = df.drop_duplicates(
    subset=["title", "authors"]
).reset_index(drop=True)


# ==========================================
# 7. KPI CALCULATIONS
# ==========================================

total_books = len(df)

average_rating = df["rating"].mean()

total_categories = df["category"].nunique()

total_authors = df["authors"].nunique()


# ==========================================
# 8. KPI DISPLAY
# ==========================================

st.markdown(
    '<div class="section-title">Dashboard Overview</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">'
    'A quick summary of the retrieved book collection.'
    '</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:

    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">BOOKS RETRIEVED</div>
        <div class="metric-value">{total_books:,}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:

    rating_text = (
        f"{average_rating:.2f} / 5"
        if pd.notna(average_rating)
        else "N/A"
    )

    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">AVERAGE RATING</div>
        <div class="metric-value">{rating_text}</div>
    </div>
    """, unsafe_allow_html=True)

with col3:

    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">BOOK CATEGORIES</div>
        <div class="metric-value">{total_categories:,}</div>
    </div>
    """, unsafe_allow_html=True)


st.caption(
    f"Search keyword: {keyword} | "
    f"API reports approximately {total_items:,} matching items. "
    f"Showing {total_books:,} unique books retrieved."
)


# ==========================================
# 9. CATEGORY FILTER
# ==========================================

st.markdown(
    '<div class="section-title">Explore Book Collection</div>',
    unsafe_allow_html=True
)

categories = sorted(
    df["category"].dropna().unique().tolist()
)

selected_category = st.selectbox(
    "Filter by category",
    ["All Categories"] + categories
)

if selected_category == "All Categories":

    filtered_df = df.copy()

else:

    filtered_df = df[
        df["category"] == selected_category
    ].copy()


# ==========================================
# 10. BOOK GALLERY WITH COVER IMAGES
# ==========================================

st.markdown(
    '<div class="section-subtitle">'
    'Browse the books retrieved from Google Books.'
    '</div>',
    unsafe_allow_html=True
)

st.caption(
    f"Displaying {len(filtered_df)} books"
)

if filtered_df.empty:

    st.info("No books available in this category.")

else:

    book_rows = [
        filtered_df.iloc[i:i+3]
        for i in range(0, len(filtered_df), 3)
    ]

    for book_row in book_rows:

        columns = st.columns(3)

        for col, (_, book) in zip(columns, book_row.iterrows()):

            with col:

                with st.container(border=True):

                    cover = book["cover"]

                    if isinstance(cover, str) and cover.strip():

                        try:
                            st.image(
                                cover,
                                width=145
                            )
                        except Exception:
                            st.caption("📚 Cover unavailable")

                    else:

                        st.markdown(
                            "📚 **Cover unavailable**"
                        )

                    st.markdown(
                        f"**{book['title']}**"
                    )

                    st.caption(
                        f"By {book['authors']}"
                    )

                    st.markdown(
                        f"""
                        <div class="book-info">
                            <b>Publisher:</b> {book['publisher']}<br>
                            <b>Published:</b> {book['published_date'] or 'Unknown'}<br>
                            <b>Category:</b> {book['category']}<br>
                            <b>Pages:</b> {int(book['pages']) if pd.notna(book['pages']) else 0}<br>
                            <b>Rating:</b> {
                                f"{book['rating']:.1f}/5"
                                if pd.notna(book['rating'])
                                else "Not rated"
                            }
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                    if isinstance(book["preview_link"], str) and book["preview_link"]:

                        st.link_button(
                            "View Book Preview ↗",
                            book["preview_link"],
                            use_container_width=True
                        )


# ==========================================
# 11. DATA VISUALIZATION
# ==========================================

st.markdown("---")

st.markdown(
    '<div class="section-title">Book Data Insights</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">'
    'Explore patterns and distributions in the book collection.'
    '</div>',
    unsafe_allow_html=True
)


# Category distribution uses all retrieved books
category_data = (
    df["category"]
    .value_counts()
    .head(10)
    .reset_index()
)

category_data.columns = [
    "Category",
    "Number of Books"
]

# Publication trend uses selected category
year_data = (
    filtered_df.dropna(subset=["published_year"])
    .groupby("published_year")
    .size()
    .reset_index(name="Number of Books")
)

col1, col2 = st.columns(2)

with col1:

    st.markdown("#### Books by Category")

    fig_category = px.bar(
        category_data,
        x="Number of Books",
        y="Category",
        orientation="h",
        color="Number of Books",
        color_continuous_scale=[
            "#F5DCC3",
            "#D98B45",
            "#243B53"
        ],
        template="plotly_white"
    )

    fig_category.update_layout(
        height=420,
        yaxis={"categoryorder": "total ascending"},
        coloraxis_showscale=False,
        margin=dict(l=10, r=10, t=20, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)"
    )

    st.plotly_chart(
        fig_category,
        use_container_width=True
    )


with col2:

    st.markdown("#### Publication Year Trend")

    if not year_data.empty:

        fig_year = px.line(
            year_data,
            x="published_year",
            y="Number of Books",
            markers=True,
            template="plotly_white"
        )

        fig_year.update_traces(
            line=dict(color=ORANGE, width=3),
            marker=dict(size=8, color=NAVY)
        )

        fig_year.update_layout(
            height=420,
            xaxis_title="Publication Year",
            yaxis_title="Number of Books",
            margin=dict(l=10, r=10, t=20, b=10),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(
            fig_year,
            use_container_width=True
        )

    else:

        st.info(
            "Publication year information is not available "
            "for the selected books."
        )


# ==========================================
# 12. DETAILED BOOK DATA
# ==========================================

st.markdown("---")

st.markdown(
    '<div class="section-title">Detailed Book Database</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">'
    'Explore the complete metadata of retrieved books.'
    '</div>',
    unsafe_allow_html=True
)

display_columns = [
    "title",
    "authors",
    "publisher",
    "published_date",
    "category",
    "pages",
    "rating",
    "rating_count"
]

display_df = filtered_df[display_columns].copy()

display_df.columns = [
    "Title",
    "Authors",
    "Publisher",
    "Published Date",
    "Category",
    "Pages",
    "Rating",
    "Rating Count"
]

st.dataframe(
    display_df,
    use_container_width=True,
    hide_index=True
)


# ==========================================
# 13. FOOTER
# ==========================================

st.markdown("""
<div class="footer">
    WORLD BOOK INSIGHT | GLOBAL BOOK DISCOVERY & ANALYTICS
    <br>
    Data Source: Google Books API
    <br>
    Built with Python, Pandas, Streamlit & Plotly
</div>
""", unsafe_allow_html=True)
