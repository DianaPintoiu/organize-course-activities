import { ComponentFixture, TestBed } from '@angular/core/testing';
import { AssignedActivitiesComponent } from './assigned-activities.component';
import { ApiService } from '../../../services/api.service';
import { provideHttpClient } from '@angular/common/http';
import { provideHttpClientTesting } from '@angular/common/http/testing';
import { of } from 'rxjs';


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
describe('AssignedActivitiesComponent', () => {
  let component: AssignedActivitiesComponent;
  let fixture: ComponentFixture<AssignedActivitiesComponent>;
  let mockApiService: jasmine.SpyObj<ApiService>;

  beforeEach(async () => {
    mockApiService = jasmine.createSpyObj('ApiService', ['getAssignedActivities', 'getProfbyId']);

    await TestBed.configureTestingModule({
      imports: [AssignedActivitiesComponent],
      providers: [
        { provide: ApiService, useValue: mockApiService }
      ]
    }).compileComponents();

    fixture = TestBed.createComponent(AssignedActivitiesComponent);
    component = fixture.componentInstance;
  });

  it('should load assigned activities on init', () => {
    const mockUserActivities = [{user_activities_id:1, activity_id: 1, user_id: 1, assigned_date: new Date(), activity: { activity_id: 1, name: 'Activity 1', duration: 30, no_of_people_per_activity: 2, activity_score: 5, maxNumberOfActivities: 3, type: 'lab' }, group_members: [] }];
    mockApiService.getAssignedActivities.and.returnValue(of(mockUserActivities));
    component.ngOnInit();
    expect(component.assignedActivities).toEqual(mockUserActivities);
  });

  it('should return "Loading..." and fetch TA if not cached', () => {
    mockApiService.getProfbyId.and.returnValue(of({user_id: 1,email:'john@example.com', firstname: 'John', lastname: 'Doe' }));
    const result = component.getTaById(123);
    expect(result).toBe('Loading...');
    expect(mockApiService.getProfbyId).toHaveBeenCalledWith(123);
  });

  it('should return fallback for null TA', () => {
    expect(component.getTaById(null)).toBe('No teaching assistant');
  });
});
