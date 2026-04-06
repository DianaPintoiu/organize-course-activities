import { Component } from '@angular/core';
import { Router } from '@angular/router';
import { AuthService } from '../../../services/auth.service';
import { FormBuilder, FormGroup, Validators } from '@angular/forms';
import { CommonModule } from '@angular/common';
import { FormsModule, ReactiveFormsModule } from '@angular/forms';
import { ActivatedRoute } from '@angular/router';
import { ApiService } from '../../../services/api.service';

@Component({
  selector: 'app-register',
  templateUrl: './register.component.html',
  standalone: true,
  imports: [CommonModule, FormsModule, ReactiveFormsModule],
  styleUrls: ['./register.component.css']
})
export class RegisterComponent {
  registerForm: FormGroup;
  errorMessage: string = '';
  showPassword = false;
  loading = false;
  token: string = '';

  constructor(
    private fb: FormBuilder,
    private authService: AuthService,
    public router: Router,
    private route: ActivatedRoute,
    private apiService: ApiService,
  ) {
    this.token = this.route.snapshot.queryParamMap.get('token') || '';
    this.registerForm = this.fb.group({
      firstname: ['', Validators.required],
      lastname: ['', Validators.required],
      email: ['', [Validators.required, Validators.email]],
      password: ['', [Validators.required, Validators.minLength(6)]],
      role: ['student', Validators.required]
    });
  }

  onSubmit(): void {
    if (!this.token) return;
    if (this.registerForm.invalid) return;

    this.loading = true;
    const { firstname, lastname, email, password, role } = this.registerForm.value;
    this.authService.register(firstname, lastname, email, password, role, this.token).subscribe({
      next: () => {
        this.router.navigate(['/login'])
        this.loading = false;
      },
      error: (err) => {
        this.errorMessage = err.error.detail || 'Registration failed'
        this.loading = false;
      }
    });
  }
}
