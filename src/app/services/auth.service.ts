import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Storage } from '@ionic/storage-angular';
import { environment } from '../../environments/environment';
import { Router } from '@angular/router';

@Injectable({
  providedIn: 'root'
})
export class AuthService {
  private apiUrl = environment.apiUrl;
  private storageInit;

  constructor(private http: HttpClient, private storage: Storage, private router: Router) {
    this.storageInit = this.storage.create();
  }

  async login(emaila: string, pasahitza: string) {
    const res = await this.http.post<{ access: string }>(`${this.apiUrl}/login/`, { emaila, pasahitza }).toPromise();
    if (res && res.access) {
      await this.saveToken(res.access);
      return true;
    }
    return false;
  }  

async register(izena: string, abizena: string, emaila: string, pasahitza: string, rola: string) {
  try {
    const body = {
      izena,
      abizena,
      emaila,
      password: pasahitza,
      rola
    };
    const headers = { 'Content-Type': 'application/json' };

    const res = await this.http.post(`${this.apiUrl}/register/`, body, { headers }).toPromise();
    return res;
  } catch (err) {
    console.error('Register error:', err);
    throw err;
  }
}


  async saveToken(token: string) {
    await this.storage.set('token', token);
  }

  async getToken() {
    return await this.storage.get('token');
  }

  async logout() {
    await this.storage.remove('token');
    this.router.navigate(['/login']);
  }
}