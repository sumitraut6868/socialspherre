from pydantic import BaseModel

class DashboardStats(BaseModel):

    total_users: int
    total_posts: int
    total_comments: int
    total_reports: int