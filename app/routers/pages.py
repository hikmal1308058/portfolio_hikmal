from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates
from app.database import get_all_projects, get_all_research

router = APIRouter()
templates = Jinja2Templates(directory="templates")


@router.get("/", response_class=None)
async def home(request: Request):
    projects = get_all_projects()
    # Parse tags into list
    for p in projects:
        p["tags_list"] = [t.strip() for t in p["tags"].split(",")]
    return templates.TemplateResponse(
        "home.html", {"request": request, "projects": projects}
    )


@router.get("/research")
async def research(request: Request):
    items = get_all_research()
    for r in items:
        if r.get("tags"):
            r["tags_list"] = [t.strip() for t in r["tags"].split(",")]
        else:
            r["tags_list"] = []
    return templates.TemplateResponse(
        "research.html", {"request": request, "research_items": items}
    )


@router.get("/skills")
async def skills(request: Request):
    return templates.TemplateResponse("skills.html", {"request": request})


@router.get("/contact")
async def contact(request: Request):
    return templates.TemplateResponse("contact.html", {"request": request})
