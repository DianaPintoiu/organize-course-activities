import { Injectable } from "@angular/core"
import { HttpClient } from "@angular/common/http"
import { type Observable, of } from "rxjs"
import type { Preference, Activity, Student, TeachingAssistant } from "../models/interfaces"

@Injectable({
  providedIn: "root",
})
export class ApiService {
  private baseUrl = "http://localhost:8080/api" // Replace with your backend URL

  constructor(private http: HttpClient) {}

  // Mock data for development - replace with real API calls
  getPreferences(): Observable<Preference[]> {
    // Mock data for now
    const mockPreferences: Preference[] = [
      { id: "1", name: "Hands-on Learning", description: "Prefer practical, hands-on activities" },
      { id: "2", name: "Group Work", description: "Enjoy collaborative group projects" },
      { id: "3", name: "Individual Study", description: "Prefer working independently" },
      { id: "4", name: "Creative Projects", description: "Enjoy creative and artistic activities" },
      { id: "5", name: "Technical Skills", description: "Focus on technical skill development" },
    ]
    return of(mockPreferences)
    // return this.http.get<Preference[]>(`${this.baseUrl}/preferences`);
  }

  getActivities(): Observable<Activity[]> {
    // Mock data for now
    const mockActivities: Activity[] = [
      {
        id: "1",
        name: "Web Development Workshop",
        description: "Learn modern web development techniques",
        duration: 120,
        numberOfPeople: 4,
        activityScore: 85,
        maxNumberOfActivities: 3,
        type: "Workshop",
        professorName: "Dr. Smith",
      },
      {
        id: "2",
        name: "Data Science Lab",
        description: "Hands-on data analysis and visualization",
        duration: 90,
        numberOfPeople: 3,
        activityScore: 90,
        maxNumberOfActivities: 2,
        type: "Lab",
        professorName: "Dr. Johnson",
      },
      {
        id: "3",
        name: "UI/UX Design Seminar",
        description: "Learn user interface and experience design principles",
        duration: 60,
        numberOfPeople: 5,
        activityScore: 80,
        maxNumberOfActivities: 4,
        type: "Seminar",
        professorName: "Prof. Davis",
      },
    ]
    return of(mockActivities)
    // return this.http.get<Activity[]>(`${this.baseUrl}/activities`);
  }

  getStudents(): Observable<Student[]> {
    // Mock data for now
    const mockStudents: Student[] = [
      { id: "1", email: "john.doe@university.edu", name: "John Doe" },
      { id: "2", email: "jane.smith@university.edu", name: "Jane Smith" },
      { id: "3", email: "mike.wilson@university.edu", name: "Mike Wilson" },
      { id: "4", email: "sarah.brown@university.edu", name: "Sarah Brown" },
      { id: "5", email: "alex.jones@university.edu", name: "Alex Jones" },
    ]
    return of(mockStudents)
    // return this.http.get<Student[]>(`${this.baseUrl}/students`);
  }

  getTeachingAssistants(): Observable<TeachingAssistant[]> {
    // Mock data for now
    const mockTAs: TeachingAssistant[] = [
      { id: "1", name: "Emily Chen", email: "emily.chen@university.edu" },
      { id: "2", name: "David Rodriguez", email: "david.rodriguez@university.edu" },
      { id: "3", name: "Lisa Wang", email: "lisa.wang@university.edu" },
    ]
    return of(mockTAs)
    // return this.http.get<TeachingAssistant[]>(`${this.baseUrl}/teaching-assistants`);
  }

  submitStudentPreferences(preferences: any): Observable<any> {
    console.log("Submitting preferences:", preferences)
    // Mock success response
    return of({ success: true, message: "Preferences submitted successfully" })
    // return this.http.post(`${this.baseUrl}/student/preferences`, preferences);
  }

  getAssignedActivities(studentId: string): Observable<Activity[]> {
    // Mock assigned activities
    const mockAssigned: Activity[] = [
      {
        id: "1",
        name: "Web Development Workshop",
        description: "Learn modern web development techniques",
        duration: 120,
        numberOfPeople: 4,
        activityScore: 85,
        maxNumberOfActivities: 3,
        type: "Workshop",
        professorName: "Dr. Smith",
        scheduledDate: new Date("2024-02-15T10:00:00"),
      },
    ]
    return of(mockAssigned)
    // return this.http.get<Activity[]>(`${this.baseUrl}/student/${studentId}/assigned-activities`);
  }

  // Professor API calls
  createActivity(activity: Activity): Observable<Activity> {
    console.log("Creating activity:", activity)
    const newActivity = { ...activity, id: Date.now().toString() }
    return of(newActivity)
    // return this.http.post<Activity>(`${this.baseUrl}/activities`, activity);
  }

  updateActivity(activity: Activity): Observable<Activity> {
    console.log("Updating activity:", activity)
    return of(activity)
    // return this.http.put<Activity>(`${this.baseUrl}/activities/${activity.id}`, activity);
  }

  scheduleActivity(activityId: string, date: Date): Observable<any> {
    console.log("Scheduling activity:", activityId, "for date:", date)
    return of({ success: true })
    // return this.http.post(`${this.baseUrl}/activities/${activityId}/schedule`, { date });
  }

  runAlgorithm(): Observable<any> {
    console.log("Running assignment algorithm")
    return of({ success: true, message: "Algorithm executed successfully" })
    // return this.http.post(`${this.baseUrl}/algorithm/run`, {});
  }
}
