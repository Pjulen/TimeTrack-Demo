from django.contrib import admin, messages
from django.urls import path
from django.shortcuts import render, redirect
from django.template.loader import get_template
from django.http import HttpResponse
from xhtml2pdf import pisa
from datetime import datetime, time
from .models import Erabiltzailea, Fitxaketa, Txostena
from .forms import PdfReportForm
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin



def get_lan_orduak(user, hasiera_data, amaiera_data):
    hasiera_datetime = datetime.combine(hasiera_data, time.min)  # 00:00:00
    amaiera_datetime = datetime.combine(amaiera_data, time.max)  # 23:59:59.999999

    fitxaketak = Fitxaketa.objects.filter(
        erabiltzailea=user,
        noiz__gte=hasiera_datetime,
        noiz__lte=amaiera_datetime
    ).order_by('noiz')

    orduak = 0
    sarrera = None
    for f in fitxaketak:
        if f.mota == 'Sarrera':
            sarrera = f.noiz
        elif f.mota == 'Irteera' and sarrera:
            orduak += (f.noiz - sarrera).total_seconds() / 3600
            sarrera = None

    return round(orduak, 2), fitxaketak


@admin.register(Erabiltzailea)
class ErabiltzaileaAdmin(BaseUserAdmin):
    model = Erabiltzailea
    list_display = ('emaila', 'izena', 'abizena', 'rola', 'is_active', 'is_staff')
    list_filter = ('is_active', 'is_staff', 'rola')
    search_fields = ('emaila', 'izena', 'abizena')
    ordering = ('emaila',)

    fieldsets = (
        (None, {'fields': ('emaila', 'password')}),
        ('Informazio pertsonala', {'fields': ('izena', 'abizena', 'rola')}),
        ('Baimenak', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Besteak', {'fields': ('last_login',)}),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('emaila', 'izena', 'abizena', 'rola', 'password1', 'password2'),
        }),
    )

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('txostena/<int:user_id>/', self.admin_site.admin_view(self.generate_pdf_view), name='generate_pdf'),
        ]
        return custom_urls + urls

    def generate_report_action(self, request, queryset):
        if queryset.count() != 1:
            self.message_user(request, "Hautatu erabiltzaile bakarra", level=messages.ERROR)
            return
        user = queryset.first()
        return redirect(f'./txostena/{user.id}/')

    generate_report_action.short_description = "Sortu PDF txostena"

    def view_fitxaketak(self, request, queryset):
        if queryset.count() != 1:
            self.message_user(request, "Hautatu erabiltzaile bakarra", level=messages.ERROR)
            return
        user = queryset.first()
        return redirect(f'/admin/core/fitxaketa/?erabiltzailea__id__exact={user.id}')

    view_fitxaketak.short_description = "Ikusi erabiltzailearen Fitxaketak"

    def view_txostenak(self, request, queryset):
        if queryset.count() != 1:
            self.message_user(request, "Hautatu erabiltzaile bakarra", level=messages.ERROR)
            return
        user = queryset.first()
        return redirect(f'/admin/core/txostena/?erabiltzailea__id__exact={user.id}')

    view_txostenak.short_description = "Ikusi erabiltzailearen Txostenak"

    actions = [generate_report_action, view_fitxaketak, view_txostenak]

    def generate_pdf_view(self, request, user_id):
        erabiltzailea = Erabiltzailea.objects.get(pk=user_id)

        if request.method == 'POST':
            form = PdfReportForm(request.POST)
            if form.is_valid():
                hasiera_data = form.cleaned_data['hasiera_data']
                amaiera_data = form.cleaned_data['amaiera_data']
                orduak_lan, fitxaketak = get_lan_orduak(erabiltzailea, hasiera_data, amaiera_data)

                context = {
                    'erabiltzailea': erabiltzailea,
                    'fitxaketak': fitxaketak,
                    'hasiera': hasiera_data,
                    'amaiera': amaiera_data,
                    'orduak_lan': orduak_lan
                }

                template = get_template('txostena_template2.html')
                html = template.render(context)

                response = HttpResponse(content_type='application/pdf')
                response['Content-Disposition'] = f'attachment; filename="txostena_{erabiltzailea.emaila}.pdf"'

                pisa_status = pisa.CreatePDF(html, dest=response)

                if pisa_status.err:
                    return HttpResponse('Errorea PDFa sortzean', status=500)

                return response
        else:
            form = PdfReportForm()

        context = {
            'form': form,
            'erabiltzailea': erabiltzailea
        }
        return render(request, 'admin/generate_pdf_form.html', context)


@admin.register(Fitxaketa)
class FitxaketaAdmin(admin.ModelAdmin):
    list_display = ('erabiltzailea', 'mota', 'noiz')
    list_filter = ('mota', 'noiz')
    search_fields = ('erabiltzailea__emaila', 'erabiltzailea__izena')


@admin.register(Txostena)
class TxostenaAdmin(admin.ModelAdmin):
    list_display = ('erabiltzailea', 'hasiera_data', 'amaiera_data')
    list_filter = ('hasiera_data',)
    search_fields = ('erabiltzailea__emaila', 'erabiltzailea__izena')