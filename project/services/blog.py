from infra.db import db
from views.request_schema import CreateBlogReq
from views.response_schema import BlogsRes, BlogFullRes

class BlogService:

    @staticmethod
    async def get_blogs():
        pass

    @staticmethod
    async def get_blog(id: int):
        pass

    @staticmethod
    async def create_blog(blog: CreateBlogReq, user_id:int):
        pass

    @staticmethod
    async def update_blog(blog_id:int, user_id:int, blog: CreateBlogReq):
        pass

    @staticmethod
    async def delete_blog(blog_id:int, user_id:int):
        pass