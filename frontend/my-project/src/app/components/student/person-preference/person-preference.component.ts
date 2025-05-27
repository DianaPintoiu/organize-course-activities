import { Component, type OnInit } from "@angular/core"
import { Router } from "@angular/router"
import { CommonModule } from "@angular/common"
import { FormsModule } from "@angular/forms"
import { ApiService } from "../../../services/api.service"
import type { Student, TeachingAssistant } from "../../../models/interfaces"

@Component({
  selector: "app-person-preference",
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: "./person-preference.component.html",
  styleUrls: ["./person-preference.component.css"],
})
export class PersonPreferenceComponent implements OnInit {
  students: Student[] = []
  teachingAssistants: TeachingAssistant[] = []
  filteredStudents: Student[] = []
  selectedPersons: Student[] = []
  selectedTA: TeachingAssistant | null = null
  searchTerm = ""
  loading = false
  maxPersons = 3

  constructor(
    private apiService: ApiService,
    private router: Router,
  ) {}

  ngOnInit(): void {
    this.loadData()
  }

  loadData(): void {
    this.loading = true

    Promise.all([this.apiService.getStudents().toPromise(), this.apiService.getTeachingAssistants().toPromise()])
      .then(([students, tas]) => {
        this.students = students || []
        this.teachingAssistants = tas || []
        this.filteredStudents = [...this.students]
        this.loading = false
        console.log(this.teachingAssistants)
      })
      .catch((error) => {
        console.error("Error loading data:", error)
        this.loading = false
      })
  }

  filterStudents(): void {
    if (!this.searchTerm.trim()) {
      this.filteredStudents = [...this.students]
    } else {
      this.filteredStudents = this.students.filter(
        (student) =>
          student.email.toLowerCase().includes(this.searchTerm.toLowerCase()) ||
          student.name.toLowerCase().includes(this.searchTerm.toLowerCase()),
      )
    }
  }

  selectPerson(student: Student): void {
    if (this.selectedPersons.length >= this.maxPersons) {
      alert(`You can only select up to ${this.maxPersons} people`)
      return
    }

    if (!this.isPersonSelected(student)) {
      this.selectedPersons.push(student)
    }
  }

  removePerson(student: Student): void {
    const index = this.selectedPersons.findIndex((p) => p.user_id === student.user_id)
    if (index > -1) {
      this.selectedPersons.splice(index, 1)
    }
  }

  isPersonSelected(student: Student): boolean {
    return this.selectedPersons.some((p) => p.user_id === student.user_id)
  }

  selectTA(ta: TeachingAssistant): void {
    this.selectedTA = ta
  }

  submitPreferences(): void {
    if (this.selectedPersons.length === 0) {
      alert("Please select at least one person")
      return
    }

    if (!this.selectedTA) {
      alert("Please select a teaching assistant")
      return
    }

    const preferences = {
      preferredPersons: this.selectedPersons.map((p) => p.user_id),
      teachingAssistant: this.selectedTA.user_id,
    }

    // Store in local storage or submit to backend
    localStorage.setItem("personPreferences", JSON.stringify(preferences))

    // Submit all preferences to backend
    this.submitAllPreferences()
  }

  private submitAllPreferences(): void {
    const allPreferences = {
      preferences: JSON.parse(localStorage.getItem("selectedPreferences") || "[]"),
      activities: JSON.parse(localStorage.getItem("selectedActivities") || "[]"),
      ...JSON.parse(localStorage.getItem("personPreferences") || "{}"),
    }

    this.apiService.submitStudentPreferences(allPreferences).subscribe({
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
