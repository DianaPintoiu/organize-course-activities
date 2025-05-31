import { Injectable } from "@angular/core"
import { HttpClient } from "@angular/common/http"
import { type Observable, of } from "rxjs"
import type { Preference, Activity, Student, TeachingAssistant } from "../models/interfaces"

@Injectable({
  providedIn: "root",
})
export class ApiService {
  private baseUrl = "http://localhost:8000" // The backend endpoint

  constructor(private http: HttpClient) {}

  // Mock data for development - replace with real API calls
  getFormPreferences(): Observable<Preference[]> {
    return this.http.get<Preference[]>(`${this.baseUrl}/form-preferences`);
  }

  getFormPreferencebyActivity(activity_id: number): Observable<Preference> {
    console.log("Fetching preference with ID:", activity_id)
    return this.http.get<Preference>(`${this.baseUrl}/form-preferences/${activity_id}`);
  }

  createFormPreference(preference: any): Observable<Preference> {
    console.log("Creating preference:", preference)
    return this.http.post<Preference>(`${this.baseUrl}/form-preferences`, preference);
  }

  updateFormPreference(preference: Preference): Observable<Preference> {
    console.log("Updating preference:", preference)

    return this.http.put<Preference>(`${this.baseUrl}/form-preferences/${preference.form_preferences_id}`, preference);
  }

  deleteFormPreference(preferenceId: number): Observable<any> {
    console.log("Deleting preference:", preferenceId)
    return this.http.delete(`${this.baseUrl}/form-preferences/${preferenceId}`);
  }

  getActivities(): Observable<Activity[]> {
    return this.http.get<Activity[]>(`${this.baseUrl}/activities`);
  }

  getStudents(): Observable<Student[]> {
    return this.http.get<Student[]>(`${this.baseUrl}/users/students`);
  }

  getStudentById(studentId: number): Observable<Student> {
    return this.http.get<Student>(`${this.baseUrl}/users/students/${studentId}`);
  }

  getTeachingAssistants(): Observable<TeachingAssistant[]> {
    return this.http.get<TeachingAssistant[]>(`${this.baseUrl}/users/teaching-assistants`);
  }

  submitStudentPreferences(preferences: any, studentId: number): Observable<any> {
    console.log("Submitting preferences:", preferences)
    return this.http.post(`${this.baseUrl}/users/student/submit-preferences/${studentId}`, preferences);
  }

  getSubmittedPreferences(): Observable<Student[]> {
    console.log("Fetching submitted preferences for all students:")  
    return this.http.get<Student[]>(`${this.baseUrl}/users/student/submitted-preferences`);
  }

  getAssignedActivities(studentId: number): Observable<Activity[]> {
    return this.http.get<Activity[]>(`${this.baseUrl}/user-activities/${studentId}`);
  }

  // Professor API calls
  createActivity(activity: Activity): Observable<Activity> {
    console.log("Creating activity:", activity)
    // const newActivity = { ...activity, id: Date.now().toString() }
    // return of(newActivity)
    return this.http.post<Activity>(`${this.baseUrl}/activities`, activity);
  }

  updateActivity(activity: Activity): Observable<Activity> {
    // console.log("Updating activity:", activity)
    // return of(activity)
    return this.http.put<Activity>(`${this.baseUrl}/activities/${activity.activity_id}`, activity);
  }

  deleteActivity(activityId: number): Observable<any> {
    console.log("Deleting activity:", activityId)
    // return of({ success: true })
    return this.http.delete(`${this.baseUrl}/activities/${activityId}`);
  }

  scheduleActivity(activityId: number, date: Date): Observable<any> {
    console.log("Scheduling activity:", activityId, "for date:", date)
    // return of({ success: true })
    return this.http.post(`${this.baseUrl}/activities/${activityId}/schedule`, { date });
  }

  deleteScheduledActivity(activityId: number, date: Date): Observable<any> {
    console.log("Deleting scheduled activity:", activityId, "for date:", date)
    return this.http.delete(`${this.baseUrl}/activities/${activityId}/schedule?date=${date.toISOString()}`);
  }

  runAlgorithm(): Observable<any> {
    console.log("Running assignment algorithm")
    return of({ success: true, message: "Algorithm executed successfully" })
    // return this.http.post(`${this.baseUrl}/algorithm/run`, {});
  }
}
