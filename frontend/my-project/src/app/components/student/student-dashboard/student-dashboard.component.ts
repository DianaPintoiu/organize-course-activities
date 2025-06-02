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
  student_id = parseInt(localStorage.getItem("userId") || "0", 10) || 0
  student: Student | null = null

  constructor(
    private apiService: ApiService,
    private router: Router
  ) {}

  ngOnInit(): void {
    console.log("StudentDashboardComponent ngOnInit called")
    console.log("Local Storage", localStorage)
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
    
    // Fetch person preferences
    this.apiService.getPersonPreferences(this.student_id).subscribe({
      next: (personPreferences) => {
        if (personPreferences) {
          this.completedSteps[1] = true
          console.log("Person Preferences:", personPreferences)
        } else {
          this.completedSteps[0] = false
        }
      },
      error: (error) => {
        console.error("Error fetching person preferences:", error)
        this.completedSteps[0] = false
      }
    })
    // Fetch student preferences
    this.apiService.getStudentPreferences(this.student_id).subscribe({
      next: (preferences) => {
        if (preferences) {
          this.completedSteps[1] = true
          console.log("Student Preferences:", preferences)
        } else {
          this.completedSteps[1] = false
        }
      }
      , error: (error) => {
        console.error("Error fetching student preferences:", error)
        this.completedSteps[0] = false
      }
    })
    // Fetch selected activities
    this.apiService.getSelectedActivities(this.student_id).subscribe({
      next: (activities) => {
        if (activities && activities.length > 0) {
          this.completedSteps[2] = true
          console.log("Activities loaded:", activities)
        } else {
          this.completedSteps[2] = false
        }
      },
      error: (error) => {
        console.error("Error fetching activities:", error)
        this.completedSteps[2] = false
      }
    })
  }

  navigateToStep(step: number): void {
    // TODO: UNCOMMENT THIS CODE TO PREVENT NAVIGATION IF STEP IS COMPLETED
    // if (step !== 3 && this.completedSteps[step]) {
    //   return; // prevent navigation if step is completed
    // }
    const routes = [
      "/student/person-preference",
      "/student/preferences",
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
