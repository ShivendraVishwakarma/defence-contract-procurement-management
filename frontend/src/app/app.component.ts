import { Component, OnInit } from '@angular/core';
import { NavigationEnd, Router } from '@angular/router';
import { filter } from 'rxjs';
import { AuthService } from './shared/auth.service';
import { ThemeService } from './shared/theme.service';
import { UserProfile } from './shared/auth.models';

@Component({
  selector: 'app-root',
  templateUrl: './app.component.html',
  styleUrls: ['./app.component.css']
})
export class AppComponent implements OnInit {
  title = 'defence-procurement-ui';
  profile: UserProfile | null = null;
  isLoginPage = false;

  get isAdmin(): boolean {
    return this.profile?.roles?.includes('ROLE_ADMIN') ?? false;
  }

  get primaryRole(): string {
    const r = this.profile?.roles?.[0] ?? '';
    return r.replace(/^ROLE_/, '');
  }

  constructor(
    private readonly auth: AuthService,
    private readonly router: Router,
    public readonly theme: ThemeService
  ) {}

  ngOnInit(): void {
    this.isLoginPage = this.router.url.startsWith('/login');
    this.router.events.pipe(filter(e => e instanceof NavigationEnd)).subscribe(() => {
      this.isLoginPage = this.router.url.startsWith('/login');
    });
    this.auth.profile$.subscribe(p => this.profile = p);
  }

  signOut(): void {
    this.auth.logout().subscribe({
      next: () => this.router.navigateByUrl('/login'),
      error: () => this.router.navigateByUrl('/login')
    });
  }
}
