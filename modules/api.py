
import requests
import pandas as pd
import streamlit as st

BASE_URL = "https://www.googleapis.com/books/v1/volumes"


@st.cache_data(ttl=3600, show_spinner=False)
def get_books(keyword="fiction", max_results=40, order="relevance"):

    params = {
        "q": keyword,
        "maxResults": max_results,
        "orderBy": order,
        "printType": "books",
        "key": st.secrets["GOOGLE_BOOKS_API_KEY"]
    }

    response = requests.get(
        BASE_URL,
        params=params,
        timeout=30
    )

    response.raise_for_status()

    data = response.json()

    books = []

    for item in data.get("items", []):

        info = item.get("volumeInfo", {})

        image_links = info.get("imageLinks", {})

        cover = (
            image_links.get("thumbnail")
            or image_links.get("smallThumbnail")
            or ""
        )

        # Mengubah URL gambar menjadi HTTPS
        if cover.startswith("http://"):
            cover = cover.replace("http://", "https://", 1)

        books.append({
            "title": info.get("title", "Unknown"),
            "authors": ", ".join(
                info.get("authors", ["Unknown"])
            ),
            "publisher": info.get("publisher", "Unknown"),
            "published_date": info.get("publishedDate", ""),
            "categories": info.get("categories", []),
            "pages": info.get("pageCount", 0),
            "rating": info.get("averageRating", None),
            "rating_count": info.get("ratingsCount", 0),
            "description": info.get("description", ""),
            "cover": cover,
            "preview_link": info.get("previewLink", "")
        })

    df = pd.DataFrame(books)

    return df, data.get("totalItems", 0)
