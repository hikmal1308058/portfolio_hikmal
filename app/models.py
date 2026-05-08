from pydantic import BaseModel, EmailStr
from typing import Optional


class ContactForm(BaseModel):
    name: str
    email: str
    subject: str
    message: str


class Project(BaseModel):
    id: Optional[int] = None
    title: str
    description: str
    tags: str
    github_url: Optional[str] = None
    demo_url: Optional[str] = None
    status: str = "active"


class Research(BaseModel):
    id: Optional[int] = None
    title: str
    authors: str
    venue: str
    year: int
    abstract: Optional[str] = None
    paper_url: Optional[str] = None
    tags: Optional[str] = None
    citations: int = 0
