import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { HttpClient } from '@angular/common/http';
import { ApiService } from '../../../services/api.service';
import { Student } from '../../../models/interfaces';

@Component({
  selector: 'app-students-with-no-preferences',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './students-with-no-preferences.component.html',
  styleUrls: ['./students-with-no-preferences.component.css'],
})
export class StudentsWithNoPreferencesComponent implements OnInit {
  students: Student[] = []
  loading = false;
  emails : string[] = [];
  successMessage = '';
  errorMessage = '';

  constructor(private apiService : ApiService) { }

  ngOnInit(): void {
    this.fetchStudents();
  }

  fetchStudents(): void {
    this.loading = true;
    this.apiService.getStudentsWithNoSubmissions().subscribe({
      next: (data) => {
        this.students = data;
        this.loading = false;
        console.log('Students with no preferences:', this.students);
        if (this.students.length === 0) {
          this.successMessage = 'All students have submitted their preferences.';
        }
      },
      error: (err) => {
        this.errorMessage = 'Failed to load students with preferences.';
        this.loading = false;
      }
    });
  }

  sendReminderEmails(): void {
    this.loading = true;
    // get emails from students
    if (this.students.length !== 0) {
      this.emails = this.students.map(student => student.email);

    console.log('Emails to send:', this.emails);
    this.apiService.sendEmailsToStudentsWithoutPreferences(this.emails).subscribe({
      next: () => {
        this.successMessage = 'Reminder emails sent successfully.';
        this.loading = false;
      },
      error: () => {
        this.errorMessage = 'Failed to send reminder emails.';
        this.loading = false;
      }
    });
  }
  else {
      this.errorMessage = 'No students available to send emails.';
      this.loading = false;
  }
  }
}
