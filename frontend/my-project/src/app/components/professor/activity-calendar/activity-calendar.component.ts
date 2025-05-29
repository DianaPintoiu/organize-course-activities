import { Component, type OnInit } from "@angular/core"
import { CommonModule } from "@angular/common"
import { FormsModule } from "@angular/forms"
import { ApiService } from "../../../services/api.service"
import type { Activity, CalendarEvent, TeachingAssistant } from "../../../models/interfaces"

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
  teachingAssistants: TeachingAssistant[] = []
  activityDates: { [activity_id: string]: Date[] } = {}

  constructor(private apiService: ApiService) {}

  ngOnInit(): void {
    this.loadActivities()
    this.loadTeachingAssistants()
    this.generateCalendarDays()
  }

  loadActivities(): void {
    this.loading = true
    this.apiService.getActivities().subscribe({
      next: (activities) => {
        this.activities = activities.sort((a, b) => a.activity_id - b.activity_id);
        this.calendarEvents = []
  
        // Populate calendar events from activity dates
        for (const activity of activities) {
          if (activity.dates && Array.isArray(activity.dates)) {
            for (const dateString of activity.dates) {
              const date = new Date(dateString)
              const event: CalendarEvent = {
                id: `${activity.activity_id}-${date.getTime()}`,
                activityId: activity.activity_id,
                title: activity.name,
                date,
                duration: activity.duration,
              }
              this.calendarEvents.push(event)
            }
          }
        }
  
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
        console.log("Teaching assistants loaded:", this.teachingAssistants)
      },
      error: (error) => {
        console.error("Error loading teaching assistants:", error)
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
      alert("Please select an activity, date, and time");
      return;
    }
  
    const newStart = new Date(`${this.selectedDate}T${this.selectedTime}`);
    console.log(newStart)
    const newEnd = new Date(newStart.getTime() + this.selectedActivity.duration * 60000);
    console.log(newEnd)
    console.log(this.calendarEvents)
    // Check for conflict with any scheduled activity
    const conflict = this.calendarEvents.some(event => {
      const existingStart = event.date;
      console.log(existingStart)
      const existingEnd = new Date(existingStart.getTime() + event.duration * 60000);
      console.log(existingEnd)
      return newStart >= existingEnd && newEnd <= existingStart;
    });
  
    if (conflict) {
      alert("This time slot overlaps with an already scheduled activity.");
      return;
    }
  
    // No conflict: proceed to schedule
    this.apiService.scheduleActivity(this.selectedActivity.activity_id, newStart).subscribe({
      next: () => {
        const newEvent: CalendarEvent = {
          id: Date.now().toString(),
          activityId: this.selectedActivity!.activity_id,
          title: this.selectedActivity!.name,
          date: newStart,
          duration: this.selectedActivity!.duration,
        };
        this.calendarEvents.push(newEvent);
  
        // Keep calendar events sorted by time
        this.calendarEvents.sort((a, b) => a.date.getTime() - b.date.getTime());
  
        this.resetSelection();
        alert("Activity scheduled successfully!");
      },
      error: (error) => {
        console.error("Error scheduling activity:", error);
        alert("Error scheduling activity. Please try again.");
      },
    });
  }
  


  getEventsForDate(date: Date): CalendarEvent[] {
    return this.calendarEvents
    .filter((event) => event.date.toDateString() === date.toDateString())
    .sort((a, b) => a.date.getTime() - b.date.getTime());
  }

  removeEvent(event: CalendarEvent): void {
    if (confirm("Are you sure you want to remove this scheduled activity?")) {
      this.apiService.deleteScheduledActivity(event.activityId, event.date).subscribe({
        next: () => {
          const index = this.calendarEvents.findIndex((e) => e.id === event.id)
          if (index > -1) {
            this.calendarEvents.splice(index, 1)
          }
          alert("Activity removed successfully!")
        },
        error: (error) => {
          console.error("Error removing activity:", error)
          alert("Error removing activity. Please try again.")
        },
      })
      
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

  getTeachingAssistantName(taId: number): string {
    if (!taId) return "No TA assigned"
    const ta = this.teachingAssistants.find((ta) => ta.user_id === taId)
    if (!ta) return "Unknown TA"
    return ta.firstname + " " + ta.lastname
  }
}
