import { Component, type OnInit } from "@angular/core"
import { Router } from "@angular/router"
import { CommonModule } from "@angular/common"
import { ApiService } from "../../../services/api.service"
import { Student } from "../../../models/interfaces"

@Component({
  selector: "app-professor-dashboard",
  standalone: true,
  imports: [CommonModule],
  templateUrl: "./professor-dashboard.component.html",
  styleUrls: ["./professor-dashboard.component.css"],
})
export class ProfessorDashboardComponent implements OnInit {
  teaching_assistant = "Professor"
  stats = {
    totalActivities: 0,
    scheduledActivities: 0,
    totalStudents: 0,
    submittedPreferences: 0,
  }
  loading = false

  constructor(
    private router: Router,
    private apiService: ApiService,
  ) {
    console.log("ProfessorDashboardComponent constructor called")
  }

  ngOnInit(): void {
    console.log("ProfessorDashboardComponent ngOnInit called")
    this.loadDashboardStats()
  }

  loadDashboardStats(): void {
    this.loading = true
    Promise.all([this.apiService.getActivities().toPromise(), this.apiService.getStudents().toPromise()])
      .then(([activities, students]) => {
        this.stats.totalActivities = activities?.length || 0
        this.stats.scheduledActivities = activities?.filter((a) => a.dates).length || 0
        this.stats.totalStudents = students?.length || 0
        this.stats.submittedPreferences = this.loadSubmittedPreferences().length || 0
        this.loading = false
        console.log("Stats loaded:", this.stats)
      })
      .catch((error) => {
        console.error("Error loading dashboard stats:", error)
        this.loading = false
      })
  }

  loadSubmittedPreferences(): Student[] {
    this.apiService.getSubmittedPreferences().subscribe({
      next: (user_submitted_preferences) => {
        localStorage.setItem("submittedPreferences", JSON.stringify(user_submitted_preferences))
      },
      error: (error) => {
        console.error("Error loading submitted preferences:", error)
        alert("Error loading submitted preferences. Please try again.")
      },
    })
    const students_with_preferences = localStorage.getItem("submittedPreferences") ? JSON.parse(localStorage.getItem("submittedPreferences") || "[]") : []
    return students_with_preferences
  }

  navigateToCreateActivity(): void {
    console.log("Navigating to create activity")
    this.router.navigate(["/professor/create-activity"])
  }

  navigateToCreatePreferences(): void {
    console.log("Navigating to create preferences")
    this.router.navigate(["/professor/create-preferences"])
  }

  navigateToCalendar(): void {
    console.log("Navigating to calendar")
    this.router.navigate(["/professor/calendar"])
  }

  runAlgorithm(): void {
    if (confirm("Are you sure you want to run the activity assignment algorithm?")) {
      this.apiService.runAlgorithm().subscribe({
        next: () => {
          alert("Algorithm executed successfully!")
          this.loadDashboardStats()
        },
        error: (error) => {
          console.error("Error running algorithm:", error)
          alert("Error running algorithm. Please try again.")
        },
      })
    }
  }
}
