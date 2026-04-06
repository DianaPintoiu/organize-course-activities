import { Injectable } from "@angular/core"
import { HttpClient } from "@angular/common/http"
import { type Observable, of } from "rxjs"
import type { Preference, Activity, Student, TeachingAssistant, UserActivity, StudentData } from "../models/interfaces"

@Injectable({
  providedIn: "root",
})
export class ApiService {
  private baseUrl = "http://localhost:8000" // The backend endpoint

  constructor(private http: HttpClient) {}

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

  getProfbyId(userId: number): Observable<TeachingAssistant> {
    console.log("Fetching Teaching Assistant with ID:", userId)
    return this.http.get<TeachingAssistant>(`${this.baseUrl}/users/prof/${userId}`);
  }

  getStudentPreferences(studentId: number): Observable<any> {
    console.log("Fetching preferences for student ID:", studentId)
    return this.http.get<any>(`${this.baseUrl}/users/student/preferences/${studentId}`);
  }

  getPersonPreferences(studentId: number): Observable<any> {
    console.log("Fetching person preferences for student ID:", studentId)
    return this.http.get<any>(`${this.baseUrl}/users/student/person-preferences/${studentId}`);
  }

  getSelectedActivities(studentId: number): Observable<any> {
    console.log("Fetching selected activities for student ID:", studentId)
    return this.http.get<any>(`${this.baseUrl}/users/student/selected-activities/${studentId}`);
  }

  getTabyId(taId: number): Observable<TeachingAssistant> {
    console.log("Fetching Teaching Assistant with ID:", taId)
    return this.http.get<TeachingAssistant>(`${this.baseUrl}/users/teaching-assistants/${taId}`);
  }

  submitStudentPreferences(preferences: any, studentId: number): Observable<any> {
    console.log("Submitting preferences:", preferences)
    return this.http.post(`${this.baseUrl}/users/student/submit-preferences/${studentId}`, preferences);
  }

  getSubmittedPreferences(): Observable<Student[]> {
    console.log("Fetching submitted preferences for all students:")  
    return this.http.get<Student[]>(`${this.baseUrl}/users/student/submitted-preferences`);
  }

  getStudentsWithNoSubmissions(): Observable<Student[]> {
    console.log("Fetching students with no submissions:")
    return this.http.get<Student[]>(`${this.baseUrl}/users/student/no-submissions`);
  }

  getAssignedActivities(studentId: number): Observable<UserActivity[]> {
    return this.http.get<UserActivity[]>(`${this.baseUrl}/user-activities/${studentId}`);
  }
  getActivityById(activityId: number): Observable<Activity> {
    console.log("Fetching activity with ID:", activityId)
    return this.http.get<Activity>(`${this.baseUrl}/activities/${activityId}`);
  }

  // Professor API calls
  createActivity(activity: Activity): Observable<Activity> {
    console.log("Creating activity:", activity)
    return this.http.post<Activity>(`${this.baseUrl}/activities`, activity);
  }

  updateActivity(activity: Activity): Observable<Activity> {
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

  // add student to db
  addStudent(student: StudentData): Observable<StudentData> {
    console.log("Adding student:", student)
    return this.http.post<StudentData>(`${this.baseUrl}/users/students`, student);
  }
  // add students from csv to db
  addStudentsFromCSV(formData: FormData): Observable<any> {
    console.log("Adding students from CSV file")
    return this.http.post(`${this.baseUrl}/users/students/upload`, formData);
  }
  sendEmailsToStudentsWithoutPreferences(emails: string[]): Observable<Student[]> {
    console.log("Sending reminder emails to students without preferences")
    return this.http.post<Student[]>(`${this.baseUrl}/users/send-reminder`, { emails });
  }

  runAlgorithm(): Observable<any> {
    console.log("Running assignment algorithm")
    return this.http.post(`${this.baseUrl}/algorithm/run`, {});
  }

  // Download assignments as Excel file
  downloadAssignmentsExcel(): Observable<Blob> {
    return this.http.get('http://localhost:8000/algorithm/assignments/download', {
      responseType: 'blob'
    });
  }
}
