import { Component } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { CommonModule } from '@angular/common';


@Component({
  selector: 'app-admin',
  templateUrl: './admin.component.html',
  imports: [CommonModule],
  styleUrls: ['./admin.component.css'],
  standalone: true
})
export class AdminComponent {
  generatedLink: string | null = null;

  constructor(private http: HttpClient) {}

  generateRegisterLink() {
    this.http.get<{ registration_link: string }>('http://localhost:8000/auth/generate-registration-token').subscribe({
      next: (res) => {
        this.generatedLink = res.registration_link;
        console.log('Registration link generated:', this.generatedLink);
      }
    });
  }
  copyLink() {
    if (this.generatedLink) {
      navigator.clipboard.writeText(this.generatedLink).then(() => {
        alert("Link copied to clipboard!");
      });
    }
  }
}
