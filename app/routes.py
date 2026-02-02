from fastapi import APIRouter, Form, Request, BackgroundTasks
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from app.core.git_ops import GitOperations
from app.core.analysis import DependencyAnalyzer
import shutil

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

@router.post("/scan", response_class=HTMLResponse)
async def scan_repo(request: Request, background_tasks: BackgroundTasks, repo_url: str = Form(...)):
    """
    HTMX endpoint to scan a repository.
    """
    try:
        # 1. Clone Repo
        try:
            repo_path = GitOperations.clone_repo(repo_url)
        except Exception as e:
             return f"<div class='p-4 bg-red-100 text-red-700 rounded'>Error cloning repo: {str(e)}</div>"

        # 2. Analyze
        analyzer = DependencyAnalyzer(repo_path)
        results = analyzer.analyze()

        # 3. Cleanup (Schedule for after response, or do it now)
        # For simplicity in this sync flow, doing it now, but ideally background task
        GitOperations.cleanup_repo(repo_path)

        # 4. Render Results Partial
        return templates.TemplateResponse("components/scan_results.html", {
            "request": request,
            "results": results,
            "repo_url": repo_url
        })

    except Exception as e:
        return f"<div class='p-4 bg-red-100 text-red-700 rounded'>Analysis failed: {str(e)}</div>"
