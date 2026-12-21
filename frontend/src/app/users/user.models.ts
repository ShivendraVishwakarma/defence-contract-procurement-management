export interface UserSummary {
  id: number;
  username: string;
  displayName: string;
  email: string;
  active: boolean;
  roles: string[];
  createdAt: string;
}

export interface CreateUserRequest {
  username: string;
  displayName: string;
  email: string;
  password: string;
  role: 'ADMIN' | 'USER';
}
