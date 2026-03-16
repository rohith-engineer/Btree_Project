from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
import pandas as pd
import json
from io import BytesIO
from django.http import FileResponse
from django.views.decorators.csrf import csrf_exempt

def login_view(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect("sheet")

    return render(request, "login.html")


@login_required
def sheet_view(request):
    return render(request, "sheet.html")



@csrf_exempt
def download_excel(request):

    data = json.loads(request.body.decode("utf-8"))["data"]

    df = pd.DataFrame(data)

    buffer = BytesIO()

    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        df.to_excel(writer, index=False)

    buffer.seek(0)

    return FileResponse(
        buffer,
        as_attachment=True,
        filename="BtreeSheet.xlsx",
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )