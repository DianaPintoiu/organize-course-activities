import { ComponentFixture, TestBed } from '@angular/core/testing';
import { ActivityPreferenceComponent } from './activity-preference.component';
import { ApiService } from '../../../services/api.service';
import { of, throwError } from 'rxjs';
import { Router } from '@angular/router';
import { provideHttpClient } from '@angular/common/http';
import { provideHttpClientTesting } from '@angular/common/http/testing';



describe('ApiService', () => {
  let service: ApiService;

  beforeEach(() => {
    TestBed.configureTestingModule({
      providers: [ApiService, provideHttpClient(), provideHttpClientTesting()]
    });
    service = TestBed.inject(ApiService);
  });

  it('should be created', () => {
    expect(service).toBeTruthy();
  });
});
describe('ActivityPreferenceComponent', () => {
  let component: ActivityPreferenceComponent;
  let fixture: ComponentFixture<ActivityPreferenceComponent>;
  let mockApiService: jasmine.SpyObj<ApiService>;
  let mockRouter: jasmine.SpyObj<Router>;

  beforeEach(async () => {
    mockApiService = jasmine.createSpyObj('ApiService', ['getActivities', 'submitStudentPreferences']);
    mockRouter = jasmine.createSpyObj('Router', ['navigate']);

    await TestBed.configureTestingModule({
      imports: [ActivityPreferenceComponent],
      providers: [
        { provide: ApiService, useValue: mockApiService },
        { provide: Router, useValue: mockRouter },
      ]
    }).compileComponents();

    fixture = TestBed.createComponent(ActivityPreferenceComponent);
    component = fixture.componentInstance;
  });

  it('should load and filter activities on init', () => {
    const mockActivities = [
      { activity_id: 1, name: 'Lab A', type: 'lab', teaching_assistant: 2, duration: 20, no_of_people_per_activity: 2, activity_score: 1, maxNumberOfActivities: 3 },
      { activity_id: 2, name: 'Curs A', type: 'curs', teaching_assistant: 3, duration: 30, no_of_people_per_activity: 3, activity_score: 2, maxNumberOfActivities: 3 },
    ];
    localStorage.setItem('personPreferences', JSON.stringify({ teachingAssistant: 2 }));
    mockApiService.getActivities.and.returnValue(of(mockActivities));

    component.ngOnInit();

    expect(component.availableActivities.length).toBe(2);
    expect(component.filteredActivities.length).toBe(2);
    expect(mockApiService.getActivities).toHaveBeenCalled();
  });

  it('should handle error while loading activities', () => {
    spyOn(console, 'error');
    mockApiService.getActivities.and.returnValue(throwError(() => new Error('API error')));
    component.ngOnInit();
    expect(console.error).toHaveBeenCalledWith('Error loading activities:', jasmine.any(Error));
  });

  it('should submit preferences and navigate on success', () => {
    localStorage.setItem('student', JSON.stringify({ user_id: 1 }));
    localStorage.setItem('selectedPreferences', JSON.stringify([]));
    localStorage.setItem('personPreferences', JSON.stringify({ teachingAssistant: 2 }));
    component.selectedActivities = [      { activity_id: 1, name: 'Lab A', type: 'lab', teaching_assistant: 2, duration: 20, no_of_people_per_activity: 2, activity_score: 1, maxNumberOfActivities: 3 }    ];
    mockApiService.submitStudentPreferences.and.returnValue(of({}));

    component.confirmSelection();

    expect(mockApiService.submitStudentPreferences).toHaveBeenCalled();
    expect(mockRouter.navigate).toHaveBeenCalledWith(['/student/assigned-activities']);
  });
});
