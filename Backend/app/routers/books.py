from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from fastapi.responses import Response
from sqlalchemy.orm import Session
from app.schemas.book import BookAdd, BookUpdate, BookResponse
from app.controllers import book_controller
from app.dependencies import get_db
from app.middleware.auth_middleware import get_current_user

router = APIRouter()

@router.get("/", response_model=list[BookResponse])
def get_books(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    books = book_controller.get_all(db, current_user.id)
    for book in books:
        book.has_pdf = book.pdf_data is not None
    return books

@router.post("/", response_model=BookResponse)
def add_book(data: BookAdd, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    book = book_controller.add(db, data, current_user.id)
    book.has_pdf = False 
    return book

@router.put("/{book_id}", response_model=BookResponse)
def update_book(book_id: int, changes: BookUpdate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    book = book_controller.update(db, book_id, current_user.id, changes)
    book.has_pdf = book.pdf_data is not None
    return book

@router.delete("/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return book_controller.delete(db, book_id, current_user.id)

@router.delete("/")
def delete_all_books(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return book_controller.delete_all(db, current_user.id)

@router.post("/{book_id}/pdf")
async def upload_pdf(
    book_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")
    
    pdf_bytes = await file.read()
    return book_controller.upload_pdf(db, book_id, current_user.id, pdf_bytes, file.filename)

@router.get("/{book_id}/pdf")
def get_pdf(
    book_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    pdf_bytes, filename = book_controller.download_pdf(db, book_id, current_user.id)

    return Response(
        content= pdf_bytes,
        media_type="application/pdf",
        headers={
            "Content-Disposition": f'inline; filename="{filename}"'
        }
    )