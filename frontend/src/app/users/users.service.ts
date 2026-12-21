import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { CreateUserRequest, UserSummary } from './user.models';

@Injectable({ providedIn: 'root' })
export class UsersService {
  constructor(private readonly http: HttpClient) {}

  list(): Observable<UserSummary[]> {
    return this.http.get<UserSummary[]>('/api/admin/users', { withCredentials: true });
  }

  create(request: CreateUserRequest): Observable<UserSummary> {
    return this.http.post<UserSummary>('/api/admin/users', request, { withCredentials: true });
  }

  updateStatus(id: number, active: boolean): Observable<UserSummary> {
    return this.http.patch<UserSummary>(`/api/admin/users/${id}/status`, { active }, { withCredentials: true });
  }
}
