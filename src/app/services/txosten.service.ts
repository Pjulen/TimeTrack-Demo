import { Injectable } from '@angular/core';
import { HttpClient, HttpHeaders } from '@angular/common/http';
import { environment } from '../../environments/environment';
import { Observable } from 'rxjs';

@Injectable({
  providedIn: 'root',
})
export class TxostenService {
  private apiUrl = environment.apiUrl;

  constructor(private http: HttpClient) {}

  getTxostena(token: string, hasiera: string, amaiera: string): Observable<any> {
    const headers = new HttpHeaders({
      Authorization: `Bearer ${token}`,
    });

    const url = `${this.apiUrl}/txostenak/?hasiera_data=${hasiera}&amaiera_data=${amaiera}`;
    return this.http.get<any>(url, { headers });
  }
  downloadTxostenaPDF(token: string, hasiera: string, amaiera: string) {
    const headers = new HttpHeaders({ Authorization: `Bearer ${token}` });
    const url = `${this.apiUrl}/txostenak/pdf/?hasiera_data=${hasiera}&amaiera_data=${amaiera}`;
    return this.http.get(url, { headers, responseType: 'blob' });
  }
}