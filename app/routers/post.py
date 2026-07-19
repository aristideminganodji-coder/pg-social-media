from fastapi import APIRouter,HTTPException,status,Depends,Response
from app.dependancies import get_db
from sqlalchemy.orm import Session
from app import schemas,models
from typing import List


router=APIRouter(prefix="/posts",tags=["Post"])

@router.get("/",response_model=List[schemas.Post])
def get_posts(skip:int=0,limit:int=10,db:Session=Depends(get_db)):
    posts=db.query(models.Post).offset(skip).limit(limit).all()
    return posts


@router.get("/{id}",response_model=schemas.Post)
def get_post(post_id:int,db:Session=Depends(get_db)):
    post=db.query(models.Post).filter(models.Post.id==post_id).first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"post not found")
    
    return post


@router.post("/",status_code=status.HTTP_201_CREATED,response_model=schemas.Post)
def create_post(post:schemas.PostCreate,db:Session=Depends(get_db)):
    user=db.query(models.User).filter(models.User.id==post.owner_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"user not found")
    
    new_post=models.Post(**post.dict())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post


@router.put("/{id}",response_model=schemas.Post)
def update_post(post_id:int,updated_post:schemas.PostCreate,db:Session=Depends(get_db)):
    post_query=db.query(models.Post).filter(models.Post.id==post_id)
    post=post_query.first()
    if post == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"post with id:{post_id} not exist")
    
    post_query.update(updated_post.dict(),synchronize_session=False)

    db.commit()

    return post_query.first()
    


@router.delete("/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_post(post_id:int,db:Session=Depends(get_db)):
    post_query=db.query(models.Post).filter(models.Post.id==post_id)
    post=post_query.first()
    if post == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"post with id:{post_id} does not exist")
    
    post_query.delete(synchronize_session=False)
    db.commit()

    return Response(status_code=status.HTTP_204_NO_CONTENT)