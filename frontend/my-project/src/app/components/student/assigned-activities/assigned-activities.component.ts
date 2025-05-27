import { Component, type OnInit } from "@angular/core"
import { CommonModule } from "@angular/common"
import { ApiService } from "../../../services/api.service"
import type { Activity } from "../../../models/interfaces"

@Component({
  selector: "app-assigned-activities",
  standalone: true,
  imports: [CommonModule],
  templateUrl: "./assigned-activities.component.html",
  styleUrls: ["./assigned-activities.component.css"],
})
export class AssignedActivitiesComponent implements OnInit {
  assignedActivities: Activity[] = []
  loading = false
  studentId = 1 // TODO: Replace with actual student ID from authentication context

  constructor(private apiService: ApiService) {}

  ngOnInit(): void {
    this.loadAssignedActivities()
  }

  loadAssignedActivities(): void {
    this.loading = true
    this.apiService.getAssignedActivities(this.studentId).subscribe({
      next: (activities) => {
        this.assignedActivities = activities
        this.loading = false
      },
      error: (error) => {
        console.error("Error loading assigned activities:", error)
        this.loading = false
      },
    })
  }

  formatDate(date: Date | undefined): string {
    if (!date) return "Not scheduled"
    return new Date(date).toLocaleDateString("en-US", {
      weekday: "long",
      year: "numeric",
      month: "long",
      day: "numeric",
      hour: "2-digit",
      minute: "2-digit",
    })
  }

  getActivityTypeColor(type: string): string {
    const colors: { [key: string]: string } = {
      Workshop: "#28a745",
      Lecture: "#007bff",
      Lab: "#ffc107",
      Seminar: "#17a2b8",
      Project: "#6f42c1",
    }
    return colors[type] || "#6c757d"
  }
}
