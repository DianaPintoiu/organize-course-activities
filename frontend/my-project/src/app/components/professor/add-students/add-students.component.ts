import { Component, OnInit } from '@angular/core';
import { FormBuilder, FormGroup, Validators, ReactiveFormsModule } from '@angular/forms';
import { CommonModule } from '@angular/common';
import { HttpClient } from '@angular/common/http';
import { Router } from '@angular/router';
import { ApiService } from '../../../services/api.service';

@Component({
  selector: 'app-add-students',
  standalone: true,
  imports: [CommonModule, ReactiveFormsModule],
  templateUrl: './add-students.component.html',
  styleUrls: ['./add-students.component.css']
})
export class AddStudentsComponent implements OnInit {
  studentForm: FormGroup;
  csvFile: File | null = null;

  constructor(
    private fb: FormBuilder,
    private router: Router,
    private apiService: ApiService,
  ) {
    this.studentForm = this.fb.group({
      firstname: ['', Validators.required],
      lastname: ['', Validators.required],
      email: ['', [Validators.required, Validators.email]]
    });
  }

  ngOnInit(): void {}

  onAddStudent(): void {
    const studentData = {
      ...this.studentForm.value,
      role: 'student',
      password_hash: 'chang3M3' // You might want to handle password generation differently
    };

    this.apiService.addStudent(studentData).subscribe({
      next: () => {
        alert('Student added successfully');
        this.studentForm.reset();
      },
      error: () => alert('Error adding student')
    });
  }

  onFileSelected(event: Event): void {
    const input = event.target as HTMLInputElement;
    if (input.files && input.files.length > 0) {
      this.csvFile = input.files[0];
    }
  }

  uploadCSV(): void {
    if (!this.csvFile) return;

    const formData = new FormData();
    formData.append('file', this.csvFile);

    this.apiService.addStudentsFromCSV(formData).subscribe({
      next: (res) => {
        console.log('Students uploaded:', res);
        alert('Students uploaded successfully');
        this.csvFile = null; // Reset file input
      },
      error: (err) => {
        console.error('Upload error:', err);
        alert('Upload failed: ' + (err?.error?.detail || 'Unknown error'));
      },
    });
  }
}
