import { ComponentFixture, TestBed } from '@angular/core/testing';

import { StudentsWithNoPreferencesComponent } from './students-with-no-preferences.component';

describe('StudentsWithNoPreferencesComponent', () => {
  let component: StudentsWithNoPreferencesComponent;
  let fixture: ComponentFixture<StudentsWithNoPreferencesComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [StudentsWithNoPreferencesComponent]
    })
    .compileComponents();

    fixture = TestBed.createComponent(StudentsWithNoPreferencesComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
