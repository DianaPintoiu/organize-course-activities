import { Component, type OnInit } from "@angular/core"
import { CommonModule } from "@angular/common"
import { FormsModule } from "@angular/forms"
import { ApiService } from "../../../services/api.service"
import type { Activity, CalendarEvent } from "../../../models/interfaces"

@Component({
  selector: "app-activity-calendar",
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: "./activity-calendar.component.html",
  styleUrls: ["./activity-calendar.component.css"],
})
export class ActivityCalendarComponent implements OnInit {
  activities: Activity[] = []
  calendarEvents: CalendarEvent[] = []
  selectedActivity: Activity | null = null
  selectedDate = ""
  selectedTime = ""
  currentDate = new Date()
  calendarDays: Date[] = []
  loading = false

  constructor(private apiService: ApiService) {}

  ngOnInit(): void {
    this.loadActivities()
    this.generateCalendarDays()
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

  generateCalendarDays(): void {
    const year = this.currentDate.getFullYear()
    const month = this.currentDate.getMonth()
    const firstDay = new Date(year, month, 1)
    const lastDay = new Date(year, month + 1, 0)
    const startDate = new Date(firstDay)
    startDate.setDate(startDate.getDate() - firstDay.getDay())

    this.calendarDays = []
    for (let i = 0; i < 42; i++) {
      const date = new Date(startDate)
      date.setDate(startDate.getDate() + i)
      this.calendarDays.push(date)
    }
  }

  selectActivity(activity: Activity): void {
    this.selectedActivity = activity
  }

  scheduleActivity(): void {
    if (!this.selectedActivity || !this.selectedDate || !this.selectedTime) {
      alert("Please select an activity, date, and time")
      return
    }

    const dateTime = new Date(`${this.selectedDate}T${this.selectedTime}`)

    this.apiService.scheduleActivity(this.selectedActivity.id, dateTime).subscribe({
      next: () => {
        const newEvent: CalendarEvent = {
          id: Date.now().toString(),
          activityId: this.selectedActivity!.id,
          title: this.selectedActivity!.name,
          date: dateTime,
          duration: this.selectedActivity!.duration,
        }
        this.calendarEvents.push(newEvent)
        this.resetSelection()
        alert("Activity scheduled successfully!")
      },
      error: (error) => {
        console.error("Error scheduling activity:", error)
        alert("Error scheduling activity. Please try again.")
      },
    })
  }

  getEventsForDate(date: Date): CalendarEvent[] {
    return this.calendarEvents.filter((event) => event.date.toDateString() === date.toDateString())
  }

  removeEvent(event: CalendarEvent): void {
    if (confirm("Are you sure you want to remove this scheduled activity?")) {
      const index = this.calendarEvents.findIndex((e) => e.id === event.id)
      if (index > -1) {
        this.calendarEvents.splice(index, 1)
      }
    }
  }

  resetSelection(): void {
    this.selectedActivity = null
    this.selectedDate = ""
    this.selectedTime = ""
  }

  previousMonth(): void {
    this.currentDate.setMonth(this.currentDate.getMonth() - 1)
    this.generateCalendarDays()
  }

  nextMonth(): void {
    this.currentDate.setMonth(this.currentDate.getMonth() + 1)
    this.generateCalendarDays()
  }

  runAlgorithm(): void {
    if (
      confirm(
        "Are you sure you want to run the activity assignment algorithm? This will assign activities to students based on their preferences.",
      )
    ) {
      this.apiService.runAlgorithm().subscribe({
        next: () => {
          alert("Algorithm executed successfully! Students have been assigned to activities.")
        },
        error: (error) => {
          console.error("Error running algorithm:", error)
          alert("Error running algorithm. Please try again.")
        },
      })
    }
  }

  isCurrentMonth(date: Date): boolean {
    return date.getMonth() === this.currentDate.getMonth()
  }

  isToday(date: Date): boolean {
    const today = new Date()
    return date.toDateString() === today.toDateString()
  }

  formatDate(date: Date): string {
    return date.toLocaleDateString("en-US", {
      year: "numeric",
      month: "long",
    })
  }
}
