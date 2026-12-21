import { Component, OnInit } from '@angular/core';
import { finalize } from 'rxjs';
import { CreateUserRequest, UserSummary } from './user.models';
import { UsersService } from './users.service';

@Component({
  selector: 'app-users',
  templateUrl: './users.component.html',
  styleUrls: ['./users.component.css']
})
export class UsersComponent implements OnInit {
  users: UserSummary[] = [];
  form: CreateUserRequest = { username: '', displayName: '', email: '', password: '', role: 'USER' };
  loading = true;
  saving = false;
  error = '';
  success = '';

  constructor(private readonly usersService: UsersService) {}

  ngOnInit(): void {
    this.load();
  }

  load(): void {
    this.loading = true;
    this.error = '';
    this.usersService.list().pipe(finalize(() => this.loading = false)).subscribe({
      next: rows => this.users = rows,
      error: res => this.error = res?.error?.message || 'Users could not be loaded.'
    });
  }

  create(): void {
    this.saving = true;
    this.error = '';
    this.success = '';
    this.usersService.create(this.form).pipe(finalize(() => this.saving = false)).subscribe({
      next: created => {
        this.users = [...this.users, created];
        this.form = { username: '', displayName: '', email: '', password: '', role: 'USER' };
        this.success = `User "${created.username}" created.`;
      },
      error: res => this.error = res?.error?.message || 'User could not be created.'
    });
  }

  toggleStatus(user: UserSummary): void {
    this.error = '';
    this.success = '';
    this.usersService.updateStatus(user.id, !user.active).subscribe({
      next: updated => {
        this.users = this.users.map(u => u.id === updated.id ? updated : u);
        this.success = `User "${updated.username}" is now ${updated.active ? 'Active' : 'Inactive'}.`;
      },
      error: res => this.error = res?.error?.message || 'Status could not be updated.'
    });
  }

  roleLabel(role: string): string {
    return role.replace(/^ROLE_/, '');
  }
}
