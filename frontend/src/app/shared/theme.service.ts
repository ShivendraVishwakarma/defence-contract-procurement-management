import { Injectable } from '@angular/core';
import { BehaviorSubject } from 'rxjs';

@Injectable({ providedIn: 'root' })
export class ThemeService {
  private readonly storageKey = 'dp-theme';
  private readonly darkSubject = new BehaviorSubject<boolean>(false);
  readonly isDark$ = this.darkSubject.asObservable();

  constructor() {
    const saved = typeof localStorage !== 'undefined' ? localStorage.getItem(this.storageKey) : null;
    this.apply(saved === 'dark');
  }

  get isDark(): boolean {
    return this.darkSubject.value;
  }

  toggle(): void {
    this.apply(!this.darkSubject.value);
  }

  private apply(dark: boolean): void {
    this.darkSubject.next(dark);
    if (typeof document !== 'undefined') {
      if (dark) {
        document.documentElement.setAttribute('data-theme', 'dark');
      } else {
        document.documentElement.removeAttribute('data-theme');
      }
    }
    if (typeof localStorage !== 'undefined') {
      localStorage.setItem(this.storageKey, dark ? 'dark' : 'light');
    }
  }
}
