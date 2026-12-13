import { Component } from '@angular/core';
import { AuthService } from '../../services/auth.service';
import { Router } from '@angular/router';

@Component({
  selector: 'app-register',
  templateUrl: './register.page.html',
  standalone: false,
  styleUrls: ['./register.page.scss'],
})
export class RegisterPage {
  izena = '';
  abizena = '';
  emaila = '';
  pasahitza = '';
  rola = 'langilea';

  constructor(private authService: AuthService, private router: Router) {}

  async onRegister() {
    try {
      await this.authService.register(this.izena, this.abizena, this.emaila, this.pasahitza, this.rola);
      alert('Erregistratua! Saioa hasi.');
      this.router.navigate(['/login']);
    } catch (error) {
      alert('Errorea erregistratzean.');
    }
  }
}
