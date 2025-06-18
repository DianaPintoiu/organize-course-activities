import { Component, type OnInit } from "@angular/core"
import { FormBuilder,  FormGroup, Validators, ReactiveFormsModule } from "@angular/forms"
import { Router } from "@angular/router"
import { CommonModule } from "@angular/common"
import { ApiService } from "../../../services/api.service"
import { HttpClientModule } from '@angular/common/http';
import type { Activity, TeachingAssistant } from "../../../models/interfaces"

@Component({
  selector: "app-create-activity",
  standalone: true,
  imports: [CommonModule, ReactiveFormsModule],
  templateUrl: "./create-activity.component.html",
  styleUrls: ["./create-activity.component.css"],
})
export class CreateActivityComponent implements OnInit {
  activityForm: FormGroup
  activities: Activity[] = []
  loading = false
  editingActivity: Activity | null = null
  teachingAssistants: TeachingAssistant[] = []

  constructor(
    private fb: FormBuilder,
    private apiService: ApiService,
    private router: Router,
  ) {
    this.activityForm = this.fb.group({
      name: ["", [Validators.required]],
      description: [""],
      duration: ["", [Validators.required, Validators.min(1)]],
      no_of_people_per_activity: ["", [Validators.required, Validators.min(1)]],
      activity_score: ["", [Validators.required, Validators.min(0)]],
      type: ["", [Validators.required]],
      teaching_assistant: [""],
    })
  }

  ngOnInit(): void {
    this.loadActivities()
    this.loadTeachingAssistants()
  }

  loadActivities(): void {
    this.loading = true
    this.apiService.getActivities().subscribe({
      next: (activities) => {
        this.activities = activities
        this.loading = false
      },
      error: (error) => {
        console.error("Error loading activities:", error)
        this.loading = false
      },
    })
  }

  loadTeachingAssistants(): void {
    this.apiService.getTeachingAssistants().subscribe({
      next: (tas) => {
        this.teachingAssistants = tas
      },
      error: (error) => {
        console.error("Error loading teaching assistants:", error)
      },
    })
  }

  onSubmit(): void {
    if (this.activityForm.valid) {
      const activityData = this.activityForm.value

      if (this.editingActivity) {
        // Update existing activity
        const updatedActivity = { ...this.editingActivity, ...activityData }
        if (updatedActivity.teaching_assistant === "") {
          updatedActivity.teaching_assistant = undefined
        }
        this.apiService.updateActivity(updatedActivity).subscribe({
          next: (activity) => {
            const index = this.activities.findIndex((a) => a.activity_id === activity.activity_id)
            if (index > -1) {
              this.activities[index] = activity
            }
            this.resetForm()
            alert("Activity updated successfully!")
          },
          error: (error) => {
            console.error("Error updating activity:", error)
            alert("Error updating activity. Please try again.")
          },
        })
      } else {
        // Create new activity
        this.apiService.createActivity(activityData).subscribe({
          next: (activity) => {
            this.activities.push(activity)
            this.resetForm()
            alert("Activity created successfully!")
          },
          error: (error) => {
            console.error("Error creating activity:", error)
            alert("Error creating activity. Please try again.")
          },
        })
      }
    } else {
      this.markFormGroupTouched()
    }
  }

  editActivity(activity: Activity): void {
    this.editingActivity = activity
    this.activityForm.patchValue(activity)
  }

  deleteActivity(activity: Activity): void {
    if (confirm("Are you sure you want to delete this activity?")) {
      this.apiService.deleteActivity(activity.activity_id).subscribe({
        next: () => {
          const index = this.activities.findIndex((a) => a.activity_id === activity.activity_id)
          if (index > -1) {
            this.activities.splice(index, 1)
            alert("Activity deleted successfully!")
          }
        },
        error: (error) => {
          console.error("Error deleting activity:", error)
          alert("Error deleting activity. Please try again.")
        },
      })
      
    }
  }


  resetForm(): void {
    this.activityForm.reset()
    this.editingActivity = null
  }

  goToCalendar(): void {
    this.router.navigate(["/professor/calendar"])
  }

  private markFormGroupTouched(): void {
    Object.keys(this.activityForm.controls).forEach((key) => {
      const control = this.activityForm.get(key)
      control?.markAsTouched()
    })
  }

  isFieldInvalid(fieldName: string): boolean {
    const field = this.activityForm.get(fieldName)
    return !!(field && field.invalid && field.touched)
  }
  getTeachingAssistantName(taId: number | undefined): string {
    if (!taId) return "No TA assigned"
    const ta = this.teachingAssistants.find((ta) => ta.user_id === taId)
    if (!ta) return "Unknown TA"
    return ta.firstname + " " + ta.lastname
  }
}
