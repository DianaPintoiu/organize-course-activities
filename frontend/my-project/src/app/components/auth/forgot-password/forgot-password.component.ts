import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormBuilder, FormGroup, Validators, ReactiveFormsModule } from '@angular/forms';
import { HttpClient } from '@angular/common/http';
import { AuthService } from '../../../services/auth.service';
import { Router } from '@angular/router';

@Component({
  selector: 'app-forgot-password',
  standalone: true,
  imports: [CommonModule, ReactiveFormsModule],
  templateUrl: './forgot-password.component.html',
  styleUrl: './forgot-password.component.css'
})
export class ForgotPasswordComponent {
  constructor(private http: HttpClient, private authService: AuthService, private fb: FormBuilder, private router: Router ) { }
  forgotForm!: FormGroup;
  message: string = '';
  email = '';

  ngOnInit(): void {
    this.forgotForm = this.fb.group({
      email: ['', [Validators.required, Validators.email]]
    });
  }
  onSubmit() {
    if (this.forgotForm.invalid) return;
    this.email = this.forgotForm.value.email;
    console.log('Email:', this.email);
    this.authService.forgotPassword(this.email).subscribe({
      next: (response) => {
        this.message = 'Password reset link sent to your email.'
      },
      error: (error) => {
        this.message = 'Something went wrong. Try again.'
      }
    });
  }
}
