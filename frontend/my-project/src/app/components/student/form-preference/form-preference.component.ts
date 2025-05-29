import { Component, type OnInit } from "@angular/core"
import { Router } from "@angular/router"
import { CommonModule } from "@angular/common"
import { DragDropModule, type CdkDragDrop, moveItemInArray } from "@angular/cdk/drag-drop"
import { ApiService } from "../../../services/api.service"
import type { Preference } from "../../../models/interfaces"

@Component({
  selector: "app-form-preference",
  standalone: true,
  imports: [CommonModule, DragDropModule],
  templateUrl: "./form-preference.component.html",
  styleUrls: ["./form-preference.component.css"],
})
export class FormPreferenceComponent implements OnInit {
  availablePreferences: Preference[] = []
  selectedPreferences: Preference[] = []
  loading = false

  constructor(
    private apiService: ApiService,
    private router: Router,
  ) {}

  ngOnInit(): void {
    this.loadPreferences()
  }

  loadPreferences(): void {
    this.loading = true
    this.apiService.getFormPreferences().subscribe({
      next: (preferences) => {
        this.availablePreferences = preferences
        this.loading = false
        console.log("Preferences loaded:", this.availablePreferences)
      },
      error: (error) => {
        console.error("Error loading preferences:", error)
        this.loading = false
      },
    })
  }

  togglePreference(preference: Preference): void {
    const index = this.selectedPreferences.findIndex((p) => p.form_preferences_id === preference.form_preferences_id)
    if (index > -1) {
      this.selectedPreferences.splice(index, 1)
    } else {
      this.selectedPreferences.push(preference)
    }
  }

  isSelected(preference: Preference): boolean {
    return this.selectedPreferences.some((p) => p.form_preferences_id === preference.form_preferences_id)
  }

  drop(event: CdkDragDrop<Preference[]>): void {
    moveItemInArray(this.selectedPreferences, event.previousIndex, event.currentIndex)
  }

  lockInPreferences(): void {
    if (this.selectedPreferences.length === 0) {
      alert("Please select at least one preference")
      return
    }

    // Store preferences in local storage or service
    localStorage.setItem("selectedPreferences", JSON.stringify(this.selectedPreferences))
    console.log("Selected preferences:", this.selectedPreferences)
    this.router.navigate(["student/person-preference"])
  }
}
