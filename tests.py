import os
import json
from starlette.testclient import TestClient
from starlette import status
from main import app


class TestBookEndpoints:
    def test_list_books(self):
        with TestClient(app) as client:
            response = client.get("/books")
            assert response.status_code == status.HTTP_200_OK
            data = response.json()
            assert "books" in data
            assert data["total"] >= 3

    def test_create_book(self):
        with TestClient(app) as client:
            response = client.post("/books", json={"title": "New Book", "author": "Oleg Romanovich"})
            assert response.status_code == 201
            book = response.json()
            assert book["title"] == "New Book"
            self.created_id = book["id"]

    def test_get_book(self):
        with TestClient(app) as client:
            post_resp = client.post("/books", json={"title": "Test Book", "author": "Tester"})
            book_id = post_resp.json()["id"]
            response = client.get(f"/books/{book_id}")
            assert response.status_code == 200
            data = response.json()
            assert data["title"] == "Test Book"

    def test_update_book(self):
        with TestClient(app) as client:
            # створюємо книгу
            post_resp = client.post("/books", json={"title": "Old Title", "author": "Someone"})
            book_id = post_resp.json()["id"]
            response = client.put(f"/books/{book_id}", json={"title": "Updated Title", "author": "Someone"})
            assert response.status_code == 200
            data = response.json()
            assert data["title"] == "Updated Title"

    def test_delete_book(self):
        with TestClient(app) as client:
            post_resp = client.post("/books", json={"title": "Delete Me", "author": "No One"})
            book_id = post_resp.json()["id"]
            response = client.delete(f"/books/{book_id}")
            assert response.status_code == 200
            get_resp = client.get(f"/books/{book_id}")
            assert get_resp.status_code == 404

class TestJsonStorage:
    def test_json_file_created(self):
        with TestClient(app):
            assert os.path.exists("books.json")
            with open("books.json", "r", encoding="utf-8") as f:
                data = json.load(f)
                assert isinstance(data, list)
                assert len(data) > 0
