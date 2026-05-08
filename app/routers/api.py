from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
from app.models import ContactForm
from app.database import save_message, get_all_projects, get_all_research

router = APIRouter()


@router.post("/contact")
async def submit_contact(form: ContactForm):
    """Submit contact form and save to database."""
    if not form.name or not form.email or not form.message:
        raise HTTPException(status_code=400, detail="Semua field wajib diisi.")

    if "@" not in form.email:
        raise HTTPException(status_code=400, detail="Format email tidak valid.")

    msg_id = save_message(
        name=form.name,
        email=form.email,
        subject=form.subject,
        message=form.message,
    )

    return JSONResponse(
        content={
            "success": True,
            "message": f"Pesan Anda telah diterima! ID: {msg_id}. Saya akan menghubungi Anda segera.",
            "id": msg_id,
        }
    )


@router.get("/projects")
async def list_projects():
    """Get all projects as JSON."""
    projects = get_all_projects()
    for p in projects:
        p["tags_list"] = [t.strip() for t in p["tags"].split(",")]
    return {"projects": projects}


@router.get("/research")
async def list_research():
    """Get all research as JSON."""
    items = get_all_research()
    for r in items:
        r["tags_list"] = [t.strip() for t in r["tags"].split(",")] if r.get("tags") else []
    return {"research": items}


@router.get("/health")
async def health_check():
    return {"status": "ok", "service": "Hikmal Portfolio API"}
