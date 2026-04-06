import { Injectable } from '@angular/core';

@Injectable({
  providedIn: 'root'
})
export class StorageService {

  constructor() { }

  // Generic methods for localStorage
  setItem(key: string, value: any): void {
    try {
      localStorage.setItem(key, JSON.stringify(value));
    } catch (error) {
      console.error('Error saving to localStorage:', error);
    }
  }

  getItem<T>(key: string): T | null {
    try {
      const item = localStorage.getItem(key);
      return item ? JSON.parse(item) : null;
    } catch (error) {
      console.error('Error reading from localStorage:', error);
      return null;
    }
  }

  removeItem(key: string): void {
    try {
      localStorage.removeItem(key);
    } catch (error) {
      console.error('Error removing from localStorage:', error);
    }
  }

  clear(): void {
    try {
      localStorage.clear();
    } catch (error) {
      console.error('Error clearing localStorage:', error);
    }
  }

  // Specific methods for the application
  savePreferences(preferences: any): void {
    this.setItem('selectedPreferences', preferences);
  }

  getFormPreferences(): any {
    return this.getItem('selectedPreferences');
  }

  saveActivities(activities: any): void {
    this.setItem('selectedActivities', activities);
  }

  getActivities(): any {
    return this.getItem('selectedActivities');
  }

  savePersonPreferences(preferences: any): void {
    this.setItem('personPreferences', preferences);
  }

  getPersonPreferences(): any {
    return this.getItem('personPreferences');
  }

  clearAllPreferences(): void {
    this.removeItem('selectedPreferences');
    this.removeItem('selectedActivities');
    this.removeItem('personPreferences');
  }
}