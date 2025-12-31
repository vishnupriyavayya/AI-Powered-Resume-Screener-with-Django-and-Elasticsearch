from django.shortcuts import render, redirect
from .forms import ResumeUploadForm
from .utils import extract_text_from_resume
from .nlp import extract_skills
from .search import index_resume


def upload_resume(request):
    if request.method == "POST":
        form = ResumeUploadForm(request.POST, request.FILES)
        if form.is_valid():
            resume = form.save()

            file_path = resume.resume_file.path
            text = extract_text_from_resume(file_path)
            skills = extract_skills(text)

            index_resume(
                resume.id,
                resume.name,
                skills,
                text
            )

            return redirect("upload")

    else:
        form = ResumeUploadForm()

    return render(request, "resumes/upload.html", {"form": form})
from .search import search_resumes


def search_view(request):
    results = []
    query = ""

    if request.method == "POST":
        query = request.POST.get("query", "").strip()
        raw_results = search_resumes(query)

        for r in raw_results:
            src = r.get("_source", {})
            results.append({
                "name": src.get("name"),
                "skills": src.get("skills"),
            })

    return render(
        request,
        "resumes/search.html",
        {"results": results, "query": query}
    )
