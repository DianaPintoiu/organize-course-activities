import { Component, type OnInit } from "@angular/core"
import { Router } from "@angular/router"
import { CommonModule } from "@angular/common"
import { ApiService } from "../../../services/api.service"
import { Student } from "../../../models/interfaces"
import { TeachingAssistant } from "../../../models/interfaces"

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
  ta : TeachingAssistant | null = null
  loading = false

  constructor(
    private router: Router,
    private apiService: ApiService,
  ) {
    console.log("ProfessorDashboardComponent constructor called")
    this.getProfbyId()
  }

  ngOnInit(): void {
    console.log("ProfessorDashboardComponent ngOnInit called")
    this.loadDashboardStats()
  }

  getProfbyId(): void {
    const userId = parseInt(localStorage.getItem("userId") || "0", 10) || 0
    this.apiService.getProfbyId(userId).subscribe({
      next: (ta) => {
        this.ta = ta
        this.teaching_assistant = `${ta.firstname} ${ta.lastname}`
        localStorage.setItem("teachingAssistant", JSON.stringify(this.ta))
      },
      error: (error) => {
        console.error("Error loading Teaching Assistant data:", error)
      },
    })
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

  navigateToAddStudents(): void {
    console.log("Navigating to add students")
    this.router.navigate(["/professor/add-students"])
  }

  navigateToStudentsWithNoPreferences(): void {
    console.log("Navigating to students with no preferences")
    this.router.navigate(["/professor/students-with-no-preferences"])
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
  downloadAssignmentsExcel(): void {
    this.apiService.downloadAssignmentsExcel().subscribe({
      next: (blob) => {
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = 'assigned_activities.xlsx';
        a.click();
        window.URL.revokeObjectURL(url);
      },
      error: (error) => {
        console.error("Error downloading Excel file:", error);
        alert("Failed to download Excel file. Please make sure the algorithm was run first.");
      },
    });
  }
}
