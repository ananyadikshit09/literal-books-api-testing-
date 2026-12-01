import requests
import pytest

pytestmark = pytest.mark.vcr
 
API_URL = "https://literal.club/graphql/"
 
BOOK_ID = "ckgeaabxe279430zb8b71f60un"
VALID_ISBN = "9780062316110"
 
LOOKUP_ID_QUERY = """
query LookupById($bookId: String!) {
    bookById(id: $bookId) {
        id
        title
        authors {
            name
        }
    }
}
"""
 
LOOKUP_ISBN_QUERY = """
query LookupByIsbn($isbn: String!) {
    bookByIsbn(isbn: $isbn) {
        id
        title
        isbn13
        authors {
            name
        }
    }
}
"""
 
 
def lookup_book(query, variables=None):
    response = requests.post(
        API_URL,
        json={
            "query": query,
            "variables": variables or {}
        },
        timeout=20
    )
 
    return response
 
 
def check_book(book):
    assert isinstance(book, dict)
    assert isinstance(book["id"], str)
    assert len(book["id"]) > 0
    assert isinstance(book["title"], str)
    assert len(book["title"]) > 0
    assert isinstance(book["authors"], list)
 
    for author in book["authors"]:
        assert isinstance(author["name"], str)
        assert len(author["name"]) > 0
 
 
def check_response(response, operation):
    assert response.status_code == 200
 
    data = response.json()
 
    assert "errors" not in data
    assert "data" in data
    assert operation in data["data"]
 
    return data["data"][operation]
 
 
# TC01 - Lookup using an existing book ID
def test_lookup_valid_id():
    response = lookup_book(
        LOOKUP_ID_QUERY,
        {"bookId": BOOK_ID}
    )
 
    book = check_response(response, "bookById")
 
    assert book is not None
    check_book(book)
    assert book["id"] == BOOK_ID
    assert book["title"] == "Sapiens"
 
 
# TC02 - Lookup using a nonexistent book ID
def test_lookup_nonexistent_id():
    response = lookup_book(
        LOOKUP_ID_QUERY,
        {"bookId": "nonexistentbookid123456789"}
    )
 
    book = check_response(response, "bookById")
 
    assert book is None
 
 
# TC03 - Lookup using an empty book ID
def test_lookup_empty_id():
    response = lookup_book(
        LOOKUP_ID_QUERY,
        {"bookId": ""}
    )
 
    assert response.status_code == 200
    data = response.json()
 
    assert (
        data.get("data", {}).get("bookById") is None
        or "errors" in data
    )
 
 
# TC04 - Lookup using a whitespace-only ID
def test_lookup_whitespace_id():
    response = lookup_book(
        LOOKUP_ID_QUERY,
        {"bookId": "   "}
    )
 
    assert response.status_code == 200
    data = response.json()
 
    assert (
        data.get("data", {}).get("bookById") is None
        or "errors" in data
    )
 
 
# TC05 - Lookup using special characters as ID
def test_lookup_special_character_id():
    response = lookup_book(
        LOOKUP_ID_QUERY,
        {"bookId": "@#$%^&*"}
    )
 
    assert response.status_code == 200
    data = response.json()
 
    assert (
        data.get("data", {}).get("bookById") is None
        or "errors" in data
    )
 
 
# TC06 - Lookup using an existing ISBN-13
def test_lookup_valid_isbn():
    response = lookup_book(
        LOOKUP_ISBN_QUERY,
        {"isbn": VALID_ISBN}
    )
 
    book = check_response(response, "bookByIsbn")
 
    assert book is not None
    check_book(book)
    assert book["isbn13"] == VALID_ISBN
 
 
# TC07 - Lookup using a nonexistent ISBN
def test_lookup_nonexistent_isbn():
    response = lookup_book(
        LOOKUP_ISBN_QUERY,
        {"isbn": "9999999999999"}
    )
 
    book = check_response(response, "bookByIsbn")
 
    assert book is None
 
 
# TC08 - Lookup using an empty ISBN
def test_lookup_empty_isbn():
    response = lookup_book(
        LOOKUP_ISBN_QUERY,
        {"isbn": ""}
    )
 
    assert response.status_code == 200
    data = response.json()
 
    assert (
        data.get("data", {}).get("bookByIsbn") is None
        or "errors" in data
    )
 
 
# TC09 - Lookup using an invalid ISBN format
def test_lookup_invalid_isbn():
    response = lookup_book(
        LOOKUP_ISBN_QUERY,
        {"isbn": "invalid-isbn"}
    )
 
    assert response.status_code == 200
    data = response.json()
 
    assert (
        data.get("data", {}).get("bookByIsbn") is None
        or "errors" in data
    )
 
 
# TC10 - Lookup with a missing required argument
def test_lookup_missing_argument():
    query = """
    query {
        bookById {
            id
            title
        }
    }
    """
 
    response = lookup_book(query)
 
    data = response.json()
 
    assert "errors" in data
    assert len(data["errors"]) > 0