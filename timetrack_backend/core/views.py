from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from rest_framework.generics import ListCreateAPIView,ListAPIView
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.permissions import IsAdminUser
from django.contrib.auth import authenticate
from .models import Erabiltzailea, Fitxaketa, Txostena
from .serializers import RegisterSerializer, UserSerializer, FitxaketaSerializer, TxostenaSerializer
from django.contrib.auth.hashers import check_password
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from datetime import datetime
from django.template.loader import get_template
from xhtml2pdf import pisa
from io import BytesIO
from django.http import HttpResponse


class RegisterView(generics.CreateAPIView):
    queryset = Erabiltzailea.objects.all()
    serializer_class = RegisterSerializer


class LoginView(APIView):
    def post(self, request):
        emaila = request.data.get('emaila')
        pasahitza = request.data.get('pasahitza')

        user = authenticate(request, emaila=emaila, password=pasahitza)
        if user is None:
            return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)

        refresh = RefreshToken.for_user(user)
        return Response({
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        })


class MeView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        serializer = UserSerializer(request.user)
        return Response(serializer.data)


class FitxaketaListCreateView(ListCreateAPIView):
    serializer_class = FitxaketaSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Fitxaketa.objects.filter(erabiltzailea=self.request.user)

    def perform_create(self, serializer):
        serializer.save(erabiltzailea=self.request.user)


class TxostenaListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        hasiera_data = request.query_params.get('hasiera_data')
        amaiera_data = request.query_params.get('amaiera_data')

        if not hasiera_data or not amaiera_data:
            return Response({'error': 'Bi datak behar dira.'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            start = datetime.strptime(hasiera_data, "%Y-%m-%d")
            end = datetime.strptime(amaiera_data, "%Y-%m-%d")
        except ValueError:
            return Response({'error': 'Data formatu okerra.'}, status=status.HTTP_400_BAD_REQUEST)

        orduak_lan, fitxaketak = get_lan_orduak(request.user, start, end)

        return Response({
            'fitxaketa_kopurua': fitxaketak.count(),
            'orduak_lan': orduak_lan,
            'fitxaketak': FitxaketaSerializer(fitxaketak, many=True).data
        })


class TxostenaPDFView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        hasiera_data = request.GET.get('hasiera_data')
        amaiera_data = request.GET.get('amaiera_data')

        if not hasiera_data or not amaiera_data:
            return HttpResponse('Bi datak behar dira.', status=400)

        try:
            hasiera = datetime.strptime(hasiera_data, "%Y-%m-%d")
            amaiera = datetime.strptime(amaiera_data, "%Y-%m-%d")
        except ValueError:
            return HttpResponse('Data formatu okerra.', status=400)

        orduak_lan, fitxaketak = get_lan_orduak(request.user, hasiera, amaiera)

        context = {
            'erabiltzailea': request.user,
            'fitxaketak': fitxaketak,
            'hasiera_data': hasiera_data,
            'amaiera_data': amaiera_data,
            'orduak_lan': orduak_lan
        }

        template = get_template('txostena_template.html')
        html = template.render(context)

        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = 'attachment; filename="txostena.pdf"'

        pisa_status = pisa.CreatePDF(html, dest=response)

        if pisa_status.err:
            return HttpResponse('Errorea PDFa sortzean', status=500)

        return response

def get_lan_orduak(user, hasiera, amaiera):
    fitxaketak = Fitxaketa.objects.filter(
        erabiltzailea=user,
        noiz__date__range=(hasiera.date(), amaiera.date())
    ).order_by('noiz')

    total_minutuak = 0
    last_entry = None

    for fitxa in fitxaketak:
        if fitxa.mota == Fitxaketa.Mota.SARRERA:
            last_entry = fitxa.noiz
        elif fitxa.mota == Fitxaketa.Mota.IRTEERA and last_entry:
            delta = fitxa.noiz - last_entry
            if delta.total_seconds() > 0:
                total_minutuak += int(delta.total_seconds() / 60)
            last_entry = None  # reset

    return round(total_minutuak / 60, 2), fitxaketak

class LangileListaView(ListAPIView):
    queryset = Erabiltzailea.objects.filter(rola='langilea')
    serializer_class = UserSerializer
    permission_classes = [IsAdminUser]

class FitxaketaLangileView(ListAPIView):
    serializer_class = FitxaketaSerializer
    permission_classes = [IsAdminUser]

    def get_queryset(self):
        erabiltzailea_id = self.kwargs['erabiltzailea_id']
        return Fitxaketa.objects.filter(erabiltzailea_id=erabiltzailea_id).order_by('-noiz')

class TxostenaLangileView(ListAPIView):
    serializer_class = TxostenaSerializer
    permission_classes = [IsAdminUser]

    def get_queryset(self):
        erabiltzailea_id = self.kwargs['erabiltzailea_id']
        return Txostena.objects.filter(erabiltzailea_id=erabiltzailea_id).order_by('-sortu_data')

class TxostenaLangilePDFView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request, erabiltzailea_id):
        hasiera_data = request.GET.get('hasiera_data')
        amaiera_data = request.GET.get('amaiera_data')

        if not hasiera_data or not amaiera_data:
            return HttpResponse('Bi datak behar dira.', status=400)

        try:
            hasiera = datetime.strptime(hasiera_data, "%Y-%m-%d")
            amaiera = datetime.strptime(amaiera_data, "%Y-%m-%d")
        except ValueError:
            return HttpResponse('Data formatu okerra.', status=400)

        try:
            langilea = Erabiltzailea.objects.get(id=erabiltzailea_id)
        except Erabiltzailea.DoesNotExist:
            return HttpResponse('Langilea ez da existitzen.', status=404)

        orduak_lan, fitxaketak = get_lan_orduak(langilea, hasiera, amaiera)

        context = {
            'erabiltzailea': langilea,
            'fitxaketak': fitxaketak,
            'hasiera_data': hasiera_data,
            'amaiera_data': amaiera_data,
            'orduak_lan': orduak_lan
        }

        template = get_template('txostena_template.html')
        html = template.render(context)

        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="txostena_{langilea.emaila}.pdf"'

        pisa_status = pisa.CreatePDF(html, dest=response)

        if pisa_status.err:
            return HttpResponse('Errorea PDFa sortzean', status=500)

        return response