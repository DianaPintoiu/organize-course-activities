import { Component, type OnInit } from "@angular/core"
import { Router } from "@angular/router"
import { CommonModule } from "@angular/common"
import type { Student } from "../../../models/interfaces"
import { ApiService } from "../../../services/api.service"

@Component({
  selector: "app-student-dashboard",
  standalone: true,
  imports: [CommonModule],
  templateUrl: "./student-dashboard.component.html",
  styleUrls: ["./student-dashboard.component.css"],
})
export class StudentDashboardComponent implements OnInit {
  studentName = "Student"
  completedSteps: boolean[] = [false, false, false, false]
  // Mock student id
  // TODO: Replace with actual student id from authentication service or route params
  student_id = parseInt(localStorage.getItem("userId") || "0", 10) || 0
  student: Student | null = null

  constructor(
    private apiService: ApiService,
    private router: Router
  ) {}

  ngOnInit(): void {
    console.log("StudentDashboardComponent ngOnInit called")
    this.checkCompletedSteps()
    this.getStudentbyId()
  }

  getStudentbyId(): void {
    this.apiService.getStudentById(this.student_id).subscribe({
      next: (student) => {
        this.student = student
        this.studentName = `${student.firstname} ${student.lastname}`
        localStorage.setItem("student", JSON.stringify(this.student))
        console.log("Student data saved to localStorage:", localStorage)
        console.log("Student data loaded:", this.student)
      },
      error: (error) => {
        console.error("Error loading student data:", error)
      },
    })
  }
  
  get completedCount(): number {
    return this.completedSteps?.filter(step => step).length ?? 0;
  }

  checkCompletedSteps(): void {
    this.completedSteps[0] = !!localStorage.getItem("selectedPreferences")
    this.completedSteps[1] = !!localStorage.getItem("personPreferences")
    this.completedSteps[2] = !!localStorage.getItem("selectedActivities")
  }

  navigateToStep(step: number): void {
    const routes = [
      "/student/preferences",
      "/student/person-preference",
      "/student/activities",
      "/student/assigned-activities",
    ]

    console.log("Navigating to:", routes[step])
    this.router.navigate([routes[step]])
  }

  getStepStatus(step: number): string {
    if (this.completedSteps[step]) return "completed"
    if (step === 0 || this.completedSteps[step - 1]) return "available"
    return "locked"
  }
}
