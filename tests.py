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

    def test_get_book(self):
        with TestClient(app) as client:
            response = client.get("/books/1")
            assert response.status_code == 200
            book = response.json()
            assert "title" in book

    def test_update_book(self):
        with TestClient(app) as client:
            response = client.put("/books/1", json={"title": "Updated 1984", "author": "George Orwell"})
            assert response.status_code == 200
            book = response.json()
            assert book["title"] == "Updated 1984"

    def test_delete_book(self):
        with TestClient(app) as client:
            response = client.delete("/books/2")
            assert response.status_code == 200
            msg = response.json()
            assert msg["message"] == "Book deleted"


class TestJsonStorage:
    def test_json_file_created(self):
        with TestClient(app):
            assert os.path.exists("books.json")
            with open("books.json", "r", encoding="utf-8") as f:
                data = json.load(f)
                assert isinstance(data, list)
                assert len(data) > 0
