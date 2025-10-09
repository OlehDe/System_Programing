import json
from pathlib import Path
from starlette.applications import Starlette
from starlette.responses import JSONResponse
from starlette.routing import Route
from starlette.requests import Request
from starlette import status

DATA_FILE = Path("books.json")

books = {}
next_id = 1

def save_to_json():
    """Зберігає книги у файл books.json"""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(list(books.values()), f, ensure_ascii=False, indent=2)

async def startup():
    """Завантажує книги або створює стартові"""
    global books, next_id
    if DATA_FILE.exists():
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            books = {b["id"]: b for b in data}
            next_id = max(books.keys()) + 1 if books else 1
    else:
        books = {
            1: {"id": 1, "title": "1984", "author": "George Orwell"},
            2: {"id": 2, "title": "Brave New World", "author": "Aldous Huxley"},
            3: {"id": 3, "title": "Fahrenheit 451", "author": "Ray Bradbury"},
        }
        next_id = 4
        save_to_json()

async def homepage(request):
    return JSONResponse({"message": "Starlette Book API"})

async def list_books(request):
    return JSONResponse({"books": list(books.values()), "total": len(books)})

async def get_book(request):
    book_id = int(request.path_params["book_id"])
    book = books.get(book_id)
    if not book:
        return JSONResponse({"error": "Book not found"}, status_code=404)
    return JSONResponse(book)

async def create_book(request: Request):
    global next_id
    data = await request.json()
    book = {"id": next_id, "title": data["title"], "author": data["author"]}
    books[next_id] = book
    next_id += 1
    save_to_json()
    return JSONResponse(book, status_code=201)

async def update_book(request: Request):
    book_id = int(request.path_params["book_id"])
    if book_id not in books:
        return JSONResponse({"error": "Book not found"}, status_code=404)
    data = await request.json()
    books[book_id].update(data)
    save_to_json()
    return JSONResponse(books[book_id])

async def delete_book(request):
    book_id = int(request.path_params["book_id"])
    if book_id not in books:
        return JSONResponse({"error": "Book not found"}, status_code=404)
    del books[book_id]
    save_to_json()
    return JSONResponse({"message": "Book deleted"})

routes = [
    Route("/", endpoint=homepage),
    Route("/books", endpoint=list_books, methods=["GET"]),
    Route("/books", endpoint=create_book, methods=["POST"]),
    Route("/books/{book_id:int}", endpoint=get_book, methods=["GET"]),
    Route("/books/{book_id:int}", endpoint=update_book, methods=["PUT"]),
    Route("/books/{book_id:int}", endpoint=delete_book, methods=["DELETE"]),
]

app = Starlette(debug=True, routes=routes, on_startup=[startup])

# pip install starlette
# pip install uvicorn
# python -m pip install pytest
# pip install starlette uvicorn