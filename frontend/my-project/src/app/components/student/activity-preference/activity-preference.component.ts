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
  filteredActivities: Activity[] = []
  selectedActivities: Activity[] = []
  loading = false
  showConfirmDialog = false
  searchTerm = ""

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
        // constraint for lab activities, 
        // only show lab activities that have the same TA as the logged-in user
        const personPreferences = JSON.parse(localStorage.getItem("personPreferences") || "{}")
        const ta = personPreferences.teachingAssistant 
        console.log("Teaching Assistant ID:", ta) 
        if (ta) {
          console.log("Here")
          this.availableActivities = activities.filter(
            (activity) => (activity.type === "lab" && activity.teaching_assistant == ta) || activity.type === "curs" ,
          )
        } else {
          this.availableActivities = activities
        }
        this.filteredActivities = this.availableActivities // Initialize filtered activities
        this.loading = false
        console.log("Activities loaded:", this.availableActivities)
      },
      error: (error) => {
        console.error("Error loading activities:", error)
        this.loading = false
      },
    })
  }

  onSearchChange(event: Event): void {
    const target = event.target as HTMLInputElement
    this.searchTerm = target.value.toLowerCase()
    this.filterActivities()
  }

  filterActivities(): void {
    if (!this.searchTerm.trim()) {
      this.filteredActivities = this.availableActivities
    } else {
      this.filteredActivities = this.availableActivities.filter(
        (activity) =>
          activity.name.toLowerCase().includes(this.searchTerm) ||
          activity.type.toLowerCase().includes(this.searchTerm) ||
          (activity.description && activity.description.toLowerCase().includes(this.searchTerm)),
      )
    }
  }

  clearSearch(): void {
    this.searchTerm = ""
    this.filteredActivities = this.availableActivities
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
    console.log("Selected activities:", this.selectedActivities)
    this.showConfirmDialog = false
        // Submit all preferences to backend
        this.submitAllPreferences()
  }
  private submitAllPreferences(): void {
    const studentId = JSON.parse(localStorage.getItem("student") || "{}").user_id
    const allPreferences = {
      preferences: JSON.parse(localStorage.getItem("selectedPreferences") || "[]"),
      activities: this.selectedActivities.map(a => ({
        activity_id: a.activity_id,
        activity_score: a.activity_score
      })),
      ...JSON.parse(localStorage.getItem("personPreferences") || "{}"),
    }
    console.log("Submitting all preferences:", allPreferences)

    this.apiService.submitStudentPreferences(allPreferences, studentId).subscribe({
      next: () => {
        alert("Preferences submitted successfully!")
        this.router.navigate(["/student/assigned-activities"])
      },
      error: (error) => {
        console.error("Error submitting preferences:", error)
        alert("Error submitting preferences. Please try again.")
      },
    })
  }
}
