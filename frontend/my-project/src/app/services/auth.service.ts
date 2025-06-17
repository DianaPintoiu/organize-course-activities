import { inject, Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { BehaviorSubject, Observable, tap } from 'rxjs';
import { Router } from '@angular/router';
import { LoginResponse } from '../models/interfaces';

@Injectable({ providedIn: 'root' })
export class AuthService {
  private http = inject(HttpClient);
  private router = inject(Router);
  private tokenKey = 'accessToken';
  private roleKey = 'userRole';
  private userIdKey = 'userId';
  private currentUserSubject = new BehaviorSubject<string | null>(null);

  constructor() {
    this.currentUserSubject.next(localStorage.getItem(this.tokenKey));
  }

  login(email: string, password: string): Observable<LoginResponse> {
    return this.http.post<LoginResponse>('http://localhost:8000/auth/login', {
      email,
      password,
    }).pipe(tap(res => {
      localStorage.setItem(this.tokenKey, res.access_token);
      localStorage.setItem(this.roleKey, res.role);
      localStorage.setItem(this.userIdKey, res.user_id);
      this.currentUserSubject.next(res.access_token);
    }));
  }

  register(firstname: string, lastname: string, email: string, password: string, role: string, token: string): Observable<LoginResponse> {
    const user = {
      email: email,
      password: password,
      firstname: firstname,
      lastname: lastname,
      role: role
    };
    return this.http.post<LoginResponse>(`http://localhost:8000/auth/register?token=${token}`, user).pipe(tap(res => {
      localStorage.setItem(this.tokenKey, res.access_token);
      localStorage.setItem(this.roleKey, res.role);
      this.currentUserSubject.next(res.access_token);
    }));
  }

  logout(): void {
    localStorage.removeItem(this.tokenKey);
    localStorage.removeItem(this.roleKey);
    this.currentUserSubject.next(null);
    console.log('User logged out successfully');
    this.router.navigate(['/login']);
  }

  isAuthenticated(): boolean {
    return !!localStorage.getItem(this.tokenKey);
  }

  getRole(): string | null {
    return localStorage.getItem(this.roleKey);
  }
  resetPassword(token: string, new_password: string): Observable<any> {
    return this.http.post('http://localhost:8000/auth/reset-password', { token, new_password });
  }
  forgotPassword(email: string): Observable<any> {
    return this.http.post('http://localhost:8000/auth/forgot-password', { email });
  }
}
