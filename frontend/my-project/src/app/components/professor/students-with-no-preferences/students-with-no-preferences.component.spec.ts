import { ComponentFixture, TestBed } from '@angular/core/testing';
import { StudentsWithNoPreferencesComponent } from './students-with-no-preferences.component';
import { provideHttpClientTesting } from '@angular/common/http/testing';
import { provideHttpClient } from '@angular/common/http';

describe('StudentsWithNoPreferencesComponent', () => {
  let component: StudentsWithNoPreferencesComponent;
  let fixture: ComponentFixture<StudentsWithNoPreferencesComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [StudentsWithNoPreferencesComponent],
      providers: [
        provideHttpClient(),
        provideHttpClientTesting()
      ]
    }).compileComponents();

    fixture = TestBed.createComponent(StudentsWithNoPreferencesComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
