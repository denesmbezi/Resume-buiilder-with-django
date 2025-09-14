from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.template.loader import render_to_string
from io import BytesIO
from xhtml2pdf import pisa

from .forms import ResumeForm
from .models import Resume


def home(request):
    return render(request, "resumes/home.html")


def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("dashboard")
    else:
        form = UserCreationForm()
    return render(request, "registration/signup.html", {"form": form})


@login_required
def dashboard(request):
    resumes = Resume.objects.filter(user=request.user)
    return render(request, "resumes/dashboard.html", {"resumes": resumes})


@login_required
def create_resume(request):
    if request.method == "POST":
        form = ResumeForm(request.POST)
        if form.is_valid():
            resume = form.save(commit=False)
            resume.user = request.user
            resume.save()
            return redirect("resume_detail", pk=resume.pk)
    else:
        form = ResumeForm()
    return render(request, "resumes/create_resume.html", {"form": form})


@login_required
def resume_detail(request, pk):
    resume = get_object_or_404(Resume, pk=pk, user=request.user)
    template = f"resumes/templates_collection/{resume.template_choice}.html"
    return render(request, template, {"resume": resume})


# Helper to render HTML → PDF
def render_to_pdf(html_string):
    result = BytesIO()
    pdf = pisa.pisaDocument(BytesIO(html_string.encode("utf-8")), dest=result)
    if not pdf.err:
        return result.getvalue()
    return None


@login_required
def download_pdf(request, pk):
    resume = get_object_or_404(Resume, pk=pk, user=request.user)
    template = f"resumes/templates_collection/{resume.template_choice}.html"
    html = render_to_string(template, {"resume": resume})
    pdf = render_to_pdf(html)
    if pdf:
        response = HttpResponse(pdf, content_type="application/pdf")
        response["Content-Disposition"] = f'attachment; filename=resume_{resume.pk}.pdf'
        return response
    return HttpResponse("Error generating PDF", status=500)
