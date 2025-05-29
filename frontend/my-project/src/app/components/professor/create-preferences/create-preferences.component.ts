import { Component, type OnInit } from "@angular/core"
import { FormBuilder, FormGroup, Validators, ReactiveFormsModule } from "@angular/forms"
import { Router } from "@angular/router"
import { CommonModule } from "@angular/common"
import { ApiService } from "../../../services/api.service"
import type { Activity, Preference } from "../../../models/interfaces"
import { text } from "stream/consumers"

@Component({
  selector: "app-create-preferences",
  standalone: true,
  imports: [CommonModule, ReactiveFormsModule],
  templateUrl: "./create-preferences.component.html",
  styleUrls: ["./create-preferences.component.css"],
})
export class CreatePreferencesComponent implements OnInit {
  preferenceForm: FormGroup
  activities: Activity[] = []
  preferences: Preference[] = []
  filteredActivities: Activity[] = []
  loading = false
  editingPreference: Preference | null = null
  searchTerm = ""

  constructor(
    private fb: FormBuilder,
    private apiService: ApiService,
    public router: Router,
  ) {
    this.preferenceForm = this.fb.group({
      activity_id: ["", Validators.required],
      text: ["", [Validators.required, Validators.minLength(10)]],
    })
  }

  ngOnInit(): void {
    this.loadActivities()
    this.loadPreferences()
  }

  loadActivities(): void {
    this.loading = true
    this.apiService.getActivities().subscribe({
      next: (activities) => {
        this.activities = activities
        this.filteredActivities = activities // Initialize filtered activities
        this.loading = false
      },
      error: (error) => {
        console.error("Error loading activities:", error)
        this.loading = false
      },
    })
  }

  loadPreferences(): void {
    this.apiService.getFormPreferences().subscribe({
      next: (preferences) => {
        this.preferences = preferences
      },
      error: (error) => {
        console.error("Error loading preferences:", error)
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
      this.filteredActivities = this.activities
    } else {
      this.filteredActivities = this.activities.filter(
        (activity) =>
          activity.name.toLowerCase().includes(this.searchTerm) ||
          activity.type.toLowerCase().includes(this.searchTerm),
      )
    }
  }

  clearSearch(): void {
    this.searchTerm = ""
    this.filteredActivities = this.activities
  }

  onSubmit(): void {
    if (this.preferenceForm.valid) {
      const formData = this.preferenceForm.value
      const selectedActivity = this.activities.find((a) => a.activity_id === formData.activity_id)

      const preferenceData = {
        form_preferences_id: this.editingPreference?.form_preferences_id || Date.now(),
        activity_id: formData.activity_id,
        name: selectedActivity?.name || "",
        text: formData.text || "",
      }

      if (this.editingPreference) {
        // Update existing preference
        this.apiService.updateFormPreference(preferenceData).subscribe({
          next: (preference) => {
            const index = this.preferences.findIndex((p) => p.form_preferences_id === preference.form_preferences_id)
            if (index > -1) {
              this.preferences[index] = preference
            }
            this.resetForm()
            alert("Preference updated successfully!")
          },
          error: (error) => {
            console.error("Error updating preference:", error)
            alert("Error updating preference. Please try again.")
          },
        })
      } else {
        // Create new preference
        this.apiService.createFormPreference(preferenceData).subscribe({
          next: (preference) => {
            this.preferences.push(preference)
            this.resetForm()
            alert("Preference created successfully!")
          },
          error: (error) => {
            console.error("Error creating preference:", error)
            alert("Error creating preference. Please try again.")
          },
        })
      }
    } else {
      this.markFormGroupTouched()
    }
  }

  editPreference(preference: Preference): void {
    this.editingPreference = preference
    this.preferenceForm.patchValue({
      text: preference.text,
      activity_id: (preference as any).activity_id,
    })
  }

  deletePreference(preference: Preference): void {
    if (confirm("Are you sure you want to delete this preference?")) {
      this.apiService.deleteFormPreference(preference.form_preferences_id).subscribe({
        next: () => {
          const index = this.preferences.findIndex((p) => p.form_preferences_id === preference.form_preferences_id)
          if (index > -1) {
            this.preferences.splice(index, 1)
          }
          alert("Preference deleted successfully!")
        },
        error: (error) => {
          console.error("Error deleting preference:", error)
          alert("Error deleting preference. Please try again.")
        },
      })
    }
  }

  resetForm(): void {
    this.preferenceForm.reset()
    this.editingPreference = null
  }

  getActivityName(activity_id: number): string {
    const activity = this.activities.find((a) => a.activity_id === activity_id)
    return activity?.name || "Unknown Activity"
  }

  getPreferencesForActivity(activity_id: number): Preference[] {
    const filtered = this.preferences.filter((p) => (p as any).activity_id === activity_id)
    return filtered
  }

  getTotalPreferencesCount(): number {
    return this.filteredActivities.reduce((total, activity) => {
      return total + this.getPreferencesForActivity(activity.activity_id).length
    }, 0)
  }

  private markFormGroupTouched(): void {
    Object.keys(this.preferenceForm.controls).forEach((key) => {
      const control = this.preferenceForm.get(key)
      control?.markAsTouched()
    })
  }

  isFieldInvalid(fieldName: string): boolean {
    const field = this.preferenceForm.get(fieldName)
    return !!(field && field.invalid && field.touched)
  }
}
