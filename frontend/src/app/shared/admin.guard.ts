import { Injectable } from '@angular/core';
import { CanActivate, Router, UrlTree } from '@angular/router';
import { Observable, catchError, map, of } from 'rxjs';
import { AuthService } from './auth.service';

@Injectable({ providedIn: 'root' })
export class AdminGuard implements CanActivate {
  constructor(private readonly auth: AuthService, private readonly router: Router) {}

  canActivate(): Observable<boolean | UrlTree> {
    return this.auth.currentProfile().pipe(
      map(profile => profile.roles.includes('ROLE_ADMIN') ? true : this.router.parseUrl('/dashboard')),
      catchError(() => of(this.router.parseUrl('/login')))
    );
  }
}
