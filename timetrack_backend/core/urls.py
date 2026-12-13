from django.urls import path
from .views import (
    RegisterView, LoginView, MeView,
    FitxaketaListCreateView, TxostenaListCreateView, TxostenaPDFView,LangileListaView,FitxaketaLangileView,TxostenaLangileView,TxostenaLangilePDFView
)
from rest_framework_simplejwt.views import TokenRefreshView
from django.contrib import admin

urlpatterns = [
    path('register/', RegisterView.as_view()),
    path('login/', LoginView.as_view()),
    path('me/', MeView.as_view()),
    path('fitxaketak/', FitxaketaListCreateView.as_view()),
    path('txostenak/', TxostenaListCreateView.as_view(), name='txostena-generate'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('txostenak/pdf/', TxostenaPDFView.as_view(), name='txostena_pdf'),
    path('langileak/', LangileListaView.as_view(), name='langileak'),
    path('fitxaketak/<int:erabiltzailea_id>/', FitxaketaLangileView.as_view(), name='fitxaketak-langile'),
    path('txostenak/<int:erabiltzailea_id>/', TxostenaLangileView.as_view(), name='txostenak-langile'),
    path('admin/langileak/', LangileListaView.as_view(), name='langileak-lista'),
    path('admin/langileak/<int:erabiltzailea_id>/fitxaketak/', FitxaketaLangileView.as_view(), name='langile-fitxaketak'),
    path('admin/langileak/<int:erabiltzailea_id>/txostena/pdf/', TxostenaLangilePDFView.as_view(), name='langile-txostena-pdf'),
]