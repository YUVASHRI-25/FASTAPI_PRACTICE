from fastapi import FastAPI,Depends,HTTPException,status
import service as services,models,schemas
from db import get_db,SessionLocal,engine
from sqlalchemy.orm import Session

app=FastAPI()
@app.get("/books/",response_model=list[schemas.Book])
def get_all_books(db: Session = Depends(get_db)):
    return services.get_book(db)

@app.get("/books/{book_id}",response_model=schemas.Book)
def get_book_by_id(book_id:int,db: Session = Depends(get_db)):
    book=services.get_book_by_id(db,book_id)
    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Book with id {book_id} not found")
    return book
@app.post("/books/",response_model=schemas.Book)
def create_new_book(book:schemas.BookCreate,db: Session = Depends(get_db)):
    return services.create_book(db,book)


@app.put("/books/{book_id}",response_model=schemas.Book)
def update_book(book_id:int,book:schemas.BookUpdate,db: Session = Depends(get_db)):
    updated_book=services.update_book(db,book_id,book)
    if not updated_book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Book with id {book_id} not found")
    return updated_book


@app.delete("/books/{book_id}")
def delete_book(book_id:int,db: Session = Depends(get_db)):
    book=services.get_book_by_id(db,book_id)
    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Book with id {book_id} not found")
    db.delete(book)
    db.commit()
    return {"message":f"Book with id {book_id} deleted successfully"}