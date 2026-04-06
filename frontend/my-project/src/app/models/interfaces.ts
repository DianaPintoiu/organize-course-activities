export interface Preference {
    form_preferences_id: number;
    activity_id: number;
    text: string;
  }
  
  export interface Activity {
    activity_id: number;
    name: string;
    description?: string;
    duration: number;
    no_of_people_per_activity: number;
    activity_score: number;
    maxNumberOfActivities: number;
    type: string;
    teaching_assistant?: number;
    dates?: Date;
  }

  export interface AssignedUser {
    user_id: number
    firstname: string
    lastname: string
  }

  export interface UserActivity {
    user_activities_id: number;
    activity_id: number;
    user_id: number;
    assigned_date: Date;
    activity: Activity;
    group_members: AssignedUser[]
  }
  
  export interface Student {
    user_id: number;
    email: string;
    firstname: string;
    lastname: string;
  }

  export interface StudentData {
    firstname: string;
    lastname: string;
    email: string;
    password_hash: string;
    role: string;
  }
  
  export interface TeachingAssistant {
    user_id: number;
    firstname: string;
    lastname: string;
    email: string;
  }
  
  export interface UserPreferences {
    preferences: string[];
    activities: string[];
    preferredPersons: string[];
    teachingAssistant: string;
  }
  
  export interface CalendarEvent {
    id: string;
    activityId: number;
    title: string;
    date: Date;
    duration: number;
  }

  export interface LoginResponse {
    access_token: string;
    token_type: string;
    role: string;
    user_id: string;
  }