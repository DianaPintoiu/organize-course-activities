import { Component, type OnInit } from "@angular/core"
import { Router } from "@angular/router"
import { CommonModule } from "@angular/common"
import { DragDropModule, type CdkDragDrop, moveItemInArray } from "@angular/cdk/drag-drop"
import { ApiService } from "../../../services/api.service"
import type { Activity } from "../../../models/interfaces"

@Component({
  selector: "app-activity-preference",
  standalone: true,
  imports: [CommonModule, DragDropModule],
  templateUrl: "./activity-preference.component.html",
  styleUrls: ["./activity-preference.component.css"],
})
export class ActivityPreferenceComponent implements OnInit {
  availableActivities: Activity[] = []
  selectedActivities: Activity[] = []
  loading = false
  showConfirmDialog = false

  constructor(
    private apiService: ApiService,
    private router: Router,
  ) {}

  ngOnInit(): void {
    this.loadActivities()
  }

  loadActivities(): void {
    this.loading = true
    this.apiService.getActivities().subscribe({
      next: (activities) => {
        this.availableActivities = activities
        this.loading = false
        console.log("Activities loaded:", this.availableActivities)
      },
      error: (error) => {
        console.error("Error loading activities:", error)
        this.loading = false
      },
    })
  }

  toggleActivity(activity: Activity): void {
    const index = this.selectedActivities.findIndex((a) => a.activity_id === activity.activity_id)
    if (index > -1) {
      this.selectedActivities.splice(index, 1)
    } else {
      this.selectedActivities.push(activity)
    }
  }

  isSelected(activity: Activity): boolean {
    return this.selectedActivities.some((a) => a.activity_id === activity.activity_id)
  }

  drop(event: CdkDragDrop<Activity[]>): void {
    moveItemInArray(this.selectedActivities, event.previousIndex, event.currentIndex)
  }

  openConfirmDialog(): void {
    if (this.selectedActivities.length === 0) {
      alert("Please select at least one activity")
      return
    }
    this.showConfirmDialog = true
  }

  closeConfirmDialog(): void {
    this.showConfirmDialog = false
  }

  confirmSelection(): void {
    // Store activities in local storage or service
    localStorage.setItem("selectedActivities", JSON.stringify(this.selectedActivities))
    this.showConfirmDialog = false
    this.router.navigate(["/student/person-preference"])
  }
}
