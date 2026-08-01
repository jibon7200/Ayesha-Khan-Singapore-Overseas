from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from .models import Document
from .forms import DocumentForm


def document_list(request):
    query = request.GET.get("q", "")

    documents = Document.objects.select_related("passport").all()

    if query:
        documents = documents.filter(
            Q(passport_full_name_icontains=query) |
            Q(document_type__icontains=query)
        )

    documents = documents.order_by("-uploaded_at")

    context = {
        "documents": documents,
        "query": query,
    }

    return render(request, "documents/document_list.html", context)


def document_add(request):
    if request.method == "POST":
        form = DocumentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("document_list")
    else:
        form = DocumentForm()

    return render(request, "documents/document_add.html", {
        "form": form
    })

def document_detail(request, pk):
    document = get_object_or_404(Document, pk=pk)

    context = {
        "document": document,
    }

    return render(
        request,
        "documents/document_detail.html",
        context,
    )

def document_edit(request, pk):
    document = get_object_or_404(Document, pk=pk)

    if request.method == "POST":
        form = DocumentForm(request.POST, request.FILES, instance=document)

        if form.is_valid():
            form.save()
            return redirect("document_list")

    else:
        form = DocumentForm(instance=document)

    return render(
        request,
        "documents/document_add.html",
        {
            "form": form,
        },
    )

def document_delete(request, pk):
    document = get_object_or_404(Document, pk=pk)

    if request.method == "POST":
        document.delete()
        return redirect("document_list")

    return render(
        request,
        "documents/document_confirm_delete.html",
        {
            "document": document,
        },
    )