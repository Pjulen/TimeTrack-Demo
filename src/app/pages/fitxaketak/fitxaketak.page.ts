import { Component, OnInit } from '@angular/core';
import { AuthService } from '../../services/auth.service';
import { FitxaketaService } from '../../services/fitxaketa.service';
import { Router } from '@angular/router';
import { NavController } from '@ionic/angular';

@Component({
  selector: 'app-fitxaketak',
  templateUrl: './fitxaketak.page.html',
  styleUrls: ['./fitxaketak.page.scss'],
  standalone: false,
})
export class FitxaketakPage implements OnInit {
  fitxaketak: any[] = [];
  loading = false;

  constructor(
    private authService: AuthService,
    private fitxaketaService: FitxaketaService,
    private router: Router,
    private navCtrl: NavController
  ) {}

  ngOnInit() {
    this.getFitxaketak();
  }

  async getFitxaketak() {
    try {
      this.loading = true;
      const token = await this.authService.getToken();
      if (token) {
        this.fitxaketaService.getFitxaketak(token).subscribe(
          (data) => {
            this.fitxaketak = data;
            this.loading = false;
          },
          (error) => {
            console.error('Errorea tokena lortzean:', error);
            this.loading = false;
          }
        );
      }
    } catch (error) {
      console.error('Errorea tokena lortzean:', error);
    }
  }

  async handleSartuIrten(mota: string) {
    try {
      const token = await this.authService.getToken();
      if (token) {
        const geolocalizacion = await this.getGeolocalizacion();

        if (!this.isInsidePragueZone(geolocalizacion.lat, geolocalizacion.lon)) {
          alert('Ez zaude Pragan. Fitxaketa ez da baimendua.');
          return;
        }

        this.fitxaketaService.addFitxaketa(token, mota, geolocalizacion).subscribe(
          (response) => {
            console.log('Fitxaketa erregistratua:', response);
            this.getFitxaketak();
          },
          (error) => {
            console.error('Errorea fitxaketa erregistratzean:', error);
          }
        );
      }
    } catch (error) {
      console.error('Errorea tokena edo geolokalizazioa lortzean:', error);
    }
  }

  getGeolocalizacion(): Promise<{ lat: number; lon: number }> {
    return new Promise((resolve, reject) => {
      navigator.geolocation.getCurrentPosition(
        (position) => {
          resolve({
            lat: position.coords.latitude,
            lon: position.coords.longitude,
          });
        },
        (error) => {
          alert('Ezin da kokapena lortu. Mesedez, baimendu geolokalizazioa.');
          reject('Error al obtener geolocalización');
        }
      );
    });
  }

  isInsidePragueZone(lat: number, lon: number): boolean {
    const pragueLat = 50.0755;
    const pragueLon = 14.4378;
    const radiusInMeters = 3000;

    const toRadians = (degrees: number) => degrees * Math.PI / 180;

    const earthRadius = 6371000;
    const dLat = toRadians(lat - pragueLat);
    const dLon = toRadians(lon - pragueLon);

    const a =
      Math.sin(dLat / 2) * Math.sin(dLat / 2) +
      Math.cos(toRadians(pragueLat)) * Math.cos(toRadians(lat)) *
      Math.sin(dLon / 2) * Math.sin(dLon / 2);
    const c = 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1 - a));

    const distance = earthRadius * c;

    return distance <= radiusInMeters;
  }

  navigateToTxostena() {
    this.navCtrl.navigateForward('/txostenak');
  }

  canSartu(): boolean {
    if (this.fitxaketak.length === 0) return true;
    const azkena = this.fitxaketak[this.fitxaketak.length - 1];
    return azkena.mota === 'irteera';
  }

  canIrten(): boolean {
    if (this.fitxaketak.length === 0) return false;
    const azkena = this.fitxaketak[this.fitxaketak.length - 1];
    return azkena.mota === 'sarrera';
  }
}
