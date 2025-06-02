import { Component, type OnInit } from "@angular/core"
import { CommonModule } from "@angular/common"
import { ApiService } from "../../../services/api.service"
import type { Activity } from "../../../models/interfaces"
import type { UserActivity } from "../../../models/interfaces"

@Component({
  selector: "app-assigned-activities",
  standalone: true,
  imports: [CommonModule],
  templateUrl: "./assigned-activities.component.html",
  styleUrls: ["./assigned-activities.component.css"],
})
export class AssignedActivitiesComponent implements OnInit {
  assignedActivities: UserActivity[] = []
  loading = false
  studentId = parseInt(localStorage.getItem("userId") || "0", 10) || 0
  taMap: { [id: number]: string } = {}

  constructor(private apiService: ApiService) {}

  ngOnInit(): void {
    this.loadAssignedActivities()
  }

  loadAssignedActivities(): void {
    this.loading = true;
    this.apiService.getAssignedActivities(this.studentId).subscribe({
      next: (assignedActivitiesFromDB: UserActivity[]) => {
        console.log("Assigned Activities:", assignedActivitiesFromDB);
        this.assignedActivities = assignedActivitiesFromDB;
        this.loading = false;
      },
      error: (error) => {
        console.error("Error loading assigned activities:", error);
        this.loading = false;
      },
    });
  }

  getTaById(taId: number | null | undefined): string {
    if (taId == null) return "No teaching assistant"
  
    if (!this.taMap[taId]) {
      this.apiService.getProfbyId(taId).subscribe({
        next: (ta) => {
          this.taMap[taId] = `${ta.firstname} ${ta.lastname}`
        },
        error: () => {
          this.taMap[taId] = "Unavailable"
        },
      })
      return "Loading..."
    }
  
    return this.taMap[taId]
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
