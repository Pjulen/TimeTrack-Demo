import { Injectable } from '@angular/core';
import { HttpClient, HttpHeaders } from '@angular/common/http';
import { environment } from '../../environments/environment';
import { Observable } from 'rxjs';

@Injectable({
  providedIn: 'root'
})
export class FitxaketaService {
  private apiUrl = environment.apiUrl;

  constructor(private http: HttpClient) {}

  getFitxaketak(token: string): Observable<any> {
    const headers = new HttpHeaders({
      Authorization: `Bearer ${token}`,
    });
    return this.http.get(`${this.apiUrl}/fitxaketak/`, { headers });
  }

  addFitxaketa(token: string, mota: string, geolocalizacion: { lat: number; lon: number }) {
    const headers = new HttpHeaders({
      Authorization: `Bearer ${token}`,
      'Content-Type': 'application/json', 
    });

    const body = {
      mota: mota,
      kokapena_lat: geolocalizacion.lat,
      kokapena_lon: geolocalizacion.lon,
    };

    return this.http.post<any>(`${this.apiUrl}/fitxaketak/`, body, { headers });
  }
}