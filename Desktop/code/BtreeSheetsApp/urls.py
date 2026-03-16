from django.urls import path
from . import views

urlpatterns = [
    path("", views.login_view, name="login"),
    path("sheet/", views.sheet_view, name="sheet"),
    path("download/", views.download_excel, name="download"),
]