export interface Preference {
    id: string;
    name: string;
    description?: string;
  }
  
  export interface Activity {
    id: string;
    name: string;
    description?: string;
    duration: number;
    numberOfPeople: number;
    activityScore: number;
    maxNumberOfActivities: number;
    type: string;
    professorName: string;
    scheduledDate?: Date;
  }
  
  export interface Student {
    id: string;
    email: string;
    name: string;
  }
  
  export interface TeachingAssistant {
    id: string;
    name: string;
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
    activityId: string;
    title: string;
    date: Date;
    duration: number;
  }