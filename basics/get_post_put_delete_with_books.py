from fastapi import Body, FastAPI

app = FastAPI() # Create a FastAPI instance

books = [
    {"title": "To Kill a Mockingbird", "author": "Harper Lee", "category": "Fiction"},
    {"title": "1984", "author": "George Orwell", "category": "Dystopian"},
    {"title": "Animal Farm", "author": "George Orwell", "category": "Political Satire"},
    {"title": "The Great Gatsby", "author": "F. Scott Fitzgerald", "category": "Fiction"},
    {"title": "Pride and Prejudice", "author": "Jane Austen", "category": "Romance"},
    {"title": "Emma", "author": "Jane Austen", "category": "Romance"}, 
    {"title": "A Brief History of Time", "author": "Stephen Hawking", "category": "Science"},
    {"title": "The Universe in a Nutshell", "author": "Stephen Hawking", "category": "Science"},
    {"title": "The Selfish Gene", "author": "Richard Dawkins", "category": "Science"},
    {"title": "Clean Code", "author": "Robert C. Martin", "category": "Technology"},
    {"title": "Clean Architecture", "author": "Robert C. Martin", "category": "Technology"},
    {"title": "The Pragmatic Programmer", "author": "Andrew Hunt & David Thomas", "category": "Technology"},
    {"title": "Atomic Habits", "author": "James Clear", "category": "Self-Help"},
    {"title": "Deep Work", "author": "Cal Newport", "category": "Productivity"},
    {"title": "So Good They Can’t Ignore You", "author": "Cal Newport", "category": "Career"},
    {"title": "The Lean Startup", "author": "Eric Ries", "category": "Business"},
    {"title": "Thinking, Fast and Slow", "author": "Daniel Kahneman", "category": "Psychology"}
    # {"title": "Outliers", "author": "Malcolm Gladwell", "category": "Sociology"},
    # {"title": "The Tipping Point", "author": "Malcolm Gladwell", "category": "Business"},
    # {"title": "The Hobbit", "author": "J.R.R. Tolkien", "category": "Fantasy"},
    # {"title": "The Fellowship of the Ring", "author": "J.R.R. Tolkien", "category": "Fantasy"},
    # {"title": "Dune", "author": "Frank Herbert", "category": "Science Fiction"},
    # {"title": "Neuromancer", "author": "William Gibson", "category": "Cyberpunk"},
    # {"title": "Foundation", "author": "Isaac Asimov", "category": "Science Fiction"}
]

# GET: Used to retrieve data

# displays all books
@app.get("/books") 
async def read_books():
	return books

# PATH PARAMETERS: Path Parameters are request parameters that have been attached to the URL
# Order matters with Path Parameters: The execution of dynamic or static parameter runs depends on which one appears first.

# For example: "http://127.0.0.1:8000/books/The%20Alchemist"
# Note: %20 is the URL-encoded representation of a space character. 

# displays all the categories
@app.get("/books/categories") # categories is a path parameter
async def read_book_categories():
	categories = set()
	for book in books:
		categories.add(book["category"])
	return list(categories)


# displays a specific book based on the title provided in the URL
@app.get("/books/{title}") # title is a dynamic path parameter
async def read_book_titles(title: str): # title is defined as a string parameter
	for book in books:
		if title.lower() == book["title"].lower():
			return book
	return {"message": "Book not found"}


# QUERY PARAMETERS:  Query Parameters are request parameters that have been attached after “?”.
# Query Parameters have "name = value" pairs.
# For example: "127.0.0.1:8000/books/?category=math"

# displays books with a specific category
@app.get("/books/")
async def read_category_by_query(category: str):
	category_books = []
	for book in books:
		if book["category"].lower() == category.lower():
			category_books.append(book["title"])
	return category_books


# displays books based on author and category
@app.get("/books/{author}/") # Combination of Path Parameter and Query Parameter
async def read_books_by_category_and_author(author: str, category: str):
	filtered_books = []
	for book in books:
		if book["author"].lower() == author.lower() and book["category"].lower() == category.lower():
			filtered_books.append(book["title"])
	return filtered_books


# POST: Used to create data. POST can have a body that has additional information.

@app.post("/books/create_book")
async def create_new_book(new_book = Body()):
	books.append(new_book)

# PUT: Used to update data

@app.put("/books/update_book")
async def update_book(updated_book = Body()):
	for book in books:
		if book["title"].lower() == updated_book["title"].lower():
			book["author"] = updated_book["author"].title()
			book["category"] = updated_book["category"].title()


# DELETE: Used to delete data

@app.delete("/books/delete_book/{title}")
async def delete_book(title: str):
	for book in books:
		if book["title"].lower() == title.lower():
			books.remove(book)
			break


# To run the server, use the command: uvicorn books:app --reload
# or: fastapi dev books.py
