from fastapi import APIRouter, Depends, status
from core.auth.middlewares import authenticate
from services.blog import BlogService
from views.response_schema import BlogsRes, BlogFullRes, GeneralRes
from views.request_schema import CreateBlogReq
from models import User

blog_router = APIRouter(tags=['blogs'], prefix='/blog')

@blog_router.get('/', status_code=status.HTTP_200_OK, response_model=BlogsRes)
async def get_blogs():
    res = await BlogService.get_blogs()
    return res

@blog_router.get('/{blog_id}', status_code=status.HTTP_200_OK, response_model=BlogFullRes)
async def get_blog(blog_id: int):
    res = await BlogService.get_blog(blog_id)
    return res

@blog_router.post('/', status_code=status.HTTP_200_OK, response_model=GeneralRes)
async def create_blog(
    blog: CreateBlogReq,
    user:User = Depends(authenticate)
):
    res = await BlogService.create_blog(blog, user_id=user.id)
    return GeneralRes(message='Blog created successfully')

@blog_router.put('/{blog_id}', status_code=status.HTTP_200_OK, response_model=GeneralRes)
async def update_blog(
    blog_id: int,
    blog: CreateBlogReq,
    user:User = Depends(authenticate)
):
    await BlogService.update_blog(blog_id, user.id, blog)
    return GeneralRes(message="Deleted successfully")


@blog_router.delete('/{blog_id}', status_code=status.HTTP_200_OK, response_model=GeneralRes)
async def delete_blog(
    blog_id: int,
    user:User = Depends(authenticate)
):
    await BlogService.delete_blog(blog_id, user.id)
    return GeneralRes(message="Deleted successfully")