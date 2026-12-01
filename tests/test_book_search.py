import requests
import pytest

pytestmark = pytest.mark.vcr
API_URL = "https://literal.club/graphql/"

SEARCH_QUERY = """
query SearchBooks($search: String!) {
    searchBookV2(query: $search) {
        id
        title
        slug
        authors {
            name
        }
    }
}
"""


def search_books(search_term):
    response = requests.post(
        API_URL,
        json={
            "query": SEARCH_QUERY,
            "variables": {"search": search_term}
        },
        timeout=20
    )

    return response


def check_valid_response(response):
    assert response.status_code == 200

    data = response.json()

    assert "errors" not in data
    assert "data" in data
    assert "searchBookV2" in data["data"]

    books = data["data"]["searchBookV2"]

    assert isinstance(books, list)

    for book in books:
        assert isinstance(book["id"], str)
        assert len(book["id"]) > 0

        assert isinstance(book["title"], str)
        assert len(book["title"]) > 0

        assert isinstance(book["slug"], str)
        assert len(book["slug"]) > 0

        assert isinstance(book["authors"], list)

        for author in book["authors"]:
            assert isinstance(author["name"], str)
            assert len(author["name"]) > 0

    return books


# TC01 - Search using an existing book title
def test_search_valid_title():
    response = search_books("Sapiens")
    books = check_valid_response(response)

    assert len(books) > 0

    assert any(
        book["title"] == "Sapiens"
        and any(
            author["name"] == "Yuval Noah Harari"
            for author in book["authors"]
        )
        for book in books
    )


# TC02 - Search using an existing author name
def test_search_valid_author():
    response = search_books("Yuval Noah Harari")
    books = check_valid_response(response)

    assert len(books) > 0

    assert any(
        author["name"] == "Yuval Noah Harari"
        for book in books
        for author in book["authors"]
    )


# TC03 - Search for a nonexistent book title
def test_search_nonexistent_title():
    response = search_books(
        "zzzxqv987654321nonexistentbook"
    )

    books = check_valid_response(response)

    assert books == []


# TC04 - Search using an empty string
def test_search_empty_string():
    response = search_books("")
    books = check_valid_response(response)

    # Observe the API's behaviour for an empty search.
    assert isinstance(books, list)


# TC05 - Search using whitespace only
def test_search_whitespace():
    response = search_books("   ")
    books = check_valid_response(response)

    # Observe the API's behaviour for whitespace.
    assert isinstance(books, list)


# TC06 - Search using special characters
def test_search_special_characters():
    response = search_books("@#$%^&*")
    books = check_valid_response(response)

    # Check that the response remains well-formed.
    assert isinstance(books, list)


# TC07 - Search using a partial title
def test_search_partial_title():
    response = search_books("Sap")
    books = check_valid_response(response)

    assert len(books) > 0

    assert any(
        "sap" in book["title"].lower()
        for book in books
    )


# TC08 - Search using different capitalization
def test_search_lowercase_title():
    response = search_books("sapiens")
    books = check_valid_response(response)

    assert len(books) > 0

    assert any(
        book["title"].lower() == "sapiens"
        for book in books
    )


# TC09 - Search using a Unicode title
def test_search_unicode_title():
    response = search_books("Sàpiens")
    books = check_valid_response(response)

    assert isinstance(books, list)


# TC10 - Search using a numeric string
def test_search_numeric_string():
    response = search_books("123456789")
    books = check_valid_response(response)

    assert isinstance(books, list)
