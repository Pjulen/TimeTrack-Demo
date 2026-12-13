import { Component } from '@angular/core';
import { TxostenService } from '../../services/txosten.service';
import { AuthService } from '../../services/auth.service';

@Component({
  selector: 'app-txostenak',
  templateUrl: './txostenak.page.html',
  styleUrls: ['./txostenak.page.scss'],
  standalone: false
})
export class TxostenakPage {
  hasieraData: string = '';
  amaieraData: string = '';
  orduakLan: number = 0;
  fitxaketak: any[] = [];
  error: string = '';
  txostenaSortuta: boolean = false;

  constructor(
    private txostenService: TxostenService,
    private authService: AuthService
  ) {}

  async lortuTxostena() {
    this.error = '';
    this.txostenaSortuta = false;

    if (!this.hasieraData || !this.amaieraData) {
      this.error = 'Mesedez, hautatu hasiera eta amaiera datak.';
      return;
    }

    const hasiera = new Date(this.hasieraData);
    const amaiera = new Date(this.amaieraData);

    if (hasiera > amaiera) {
      this.error = 'Errorea: Hasiera data ezin da amaiera data baino handiagoa izan.';
      return;
    }

    try {
      const token = await this.authService.getToken();
      if (token) {
        this.txostenService
          .getTxostena(token, hasiera.toISOString().split('T')[0], amaiera.toISOString().split('T')[0])
          .subscribe({
            next: (data) => {
              this.orduakLan = data.orduak_lan;
              this.fitxaketak = data.fitxaketak;
              this.txostenaSortuta = true;
            },
            error: (err) => {
              console.error('Errorea:', err);
              if (err.status === 404) {
                this.error = 'Ez da fitxaketarik aurkitu emandako datetan.';
              } else if (err.status === 401) {
                this.error = 'Autentifikazio errorea: saiatu berriro saioa hasiz.';
              } else {
                this.error = 'Errore ezezaguna gertatu da.';
              }
            }
          });
      }
    } catch (err) {
      this.error = 'Errorea: ezin izan da tokena eskuratu.';
    }
  }

  async deskargatuPDF() {
    this.error = '';

    if (!this.hasieraData || !this.amaieraData) {
      this.error = 'Mesedez, hautatu hasiera eta amaiera datak.';
      return;
    }

    try {
      const token = await this.authService.getToken();
      if (token) {
        this.txostenService.downloadTxostenaPDF(
          token,
          this.hasieraData.split('T')[0],
          this.amaieraData.split('T')[0]
        )
        .subscribe({
          next: (blob) => {
            const url = window.URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = 'txostena.pdf';
            a.click();
            window.URL.revokeObjectURL(url);
          },
          error: (err) => {
            console.error('Errorea PDF deskargan:', err);
            if (err.status === 401) {
              this.error = 'Autentifikazio errorea: saiatu berriro saioa hasiz.';
            } else {
              this.error = 'Errorea PDF-a deskargatzean.';
            }
          }
        });
      }
    } catch (err) {
      this.error = 'Errorea: ezin izan da tokena eskuratu.';
    }
  }
}
