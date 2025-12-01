from infra.db import db
from views.request_schema import CreateBlogReq
from views.response_schema import Blog as BlogSchema, BlogsRes
from fastapi import HTTPException, status
from models import Blog
import sqlalchemy as sa

import logging
logger = logging.getLogger("app")

class BlogService:

    @staticmethod
    async def get_blogs():
        try:
            async with db.Session() as session:
                blogs = await session.execute(sa.select(Blog.id, Blog.name, Blog.short_desc))
                
            blogs = [BlogSchema(id=blog[0], name=blog[1], short_desc=blog[2]) for blog in blogs]
            return BlogsRes(blogs=blogs)

        except HTTPException:
            raise
        except Exception as e:
            logger.info(e)
            raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail={'message':'Iteral server error'})

    @staticmethod
    async def get_blog(id: int):
        try:
            async with db.Session() as session:
                blog = await session.execute(sa.select(Blog).where(Blog.id == id))
                blog = blog.scalars().first()
                if not blog:
                    raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail={'message':'Blog not found'})
                
                return blog

        except HTTPException:
            raise
        except Exception as e:
            logger.info(e)
            raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail={'message':'Iteral server error'})

    @staticmethod
    async def create_blog(blog: CreateBlogReq, user_id:int):
        try:
            async with db.Session() as session:
                blog_ = Blog(
                    name=blog.name,
                    short_desc=blog.short_desc,
                    description=blog.description,
                    author=user_id
                )
                session.add(blog_)
                await session.commit()

        except HTTPException:
            raise
        except Exception as e:
            logger.info(e)
            raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail={'message':'Iteral server error'})

    @staticmethod
    async def update_blog(blog_id:int, user_id:int, blog: CreateBlogReq):
        try:
            async with db.Session() as session:
                blog_ = await session.execute(
                    sa.select(Blog).where(Blog.id == blog_id)
                )
                blog_ = blog_.scalar_one_or_none()
                if not blog_:
                    raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail={'message':'Blog not found'})
                
                if blog_.author is not user_id:
                    raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail={'message':'Insufficent permission'})

                blog_.name = blog.name
                blog_.short_desc = blog.short_desc
                blog_.description = blog.description

                await session.commit()
                
        except HTTPException:
            raise
        except Exception as e:
            logger.info(e)
            raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail={'message':'Iteral server error'})
        
    @staticmethod
    async def delete_blog(blog_id:int, user_id:int):
        try:
            async with db.Session() as session:
                blog = await session.execute(
                    sa.select(Blog).where(Blog.id == blog_id)
                )
                blog = blog.scalar_one_or_none()
                if not blog:
                    raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail={'message':'Blog not found'})
                
                if blog.author is not user_id:
                    raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail={'message':'Insufficent permission'})

                await session.delete(blog)
                await session.commit()

        except HTTPException:
            raise
        except Exception as e:
            logger.info(e)
            raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail={'message':'Iteral server error'})