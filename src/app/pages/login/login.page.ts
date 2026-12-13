import { Component } from '@angular/core';
import { AuthService } from '../../services/auth.service';
import { Router } from '@angular/router';

@Component({
  selector: 'app-login',
  templateUrl: './login.page.html',
  standalone: false,
  styleUrls: ['./login.page.scss'],
})
export class LoginPage {
  emaila = '';
  pasahitza = '';

  constructor(private authService: AuthService, private router: Router) {}

  async onLogin() {
    if (!this.emaila || !this.pasahitza) {
      alert('Mesedez, bete eremu guztiak.');
      return;
    }

    if (!this.emaila.includes('@')) {
      alert('Emaila ez da baliozkoa.');
      return;
    }

    if (this.pasahitza.length < 6) {
      alert('Pasahitzak gutxienez 6 karaktere izan behar ditu.');
      return;
    }

    const success = await this.authService.login(this.emaila, this.pasahitza);
    if (success) {
      this.router.navigate(['/fitxaketak']);
    } else {
      alert('Emaila edo pasahitza txarto daude.');
    }
  }
}