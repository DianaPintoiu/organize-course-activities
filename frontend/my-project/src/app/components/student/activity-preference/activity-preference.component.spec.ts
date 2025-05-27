import { ComponentFixture, TestBed } from '@angular/core/testing';

import { ActivityPreferenceComponent } from './activity-preference.component';

describe('ActivityPreferenceComponent', () => {
  let component: ActivityPreferenceComponent;
  let fixture: ComponentFixture<ActivityPreferenceComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [ActivityPreferenceComponent]
    })
    .compileComponents();

    fixture = TestBed.createComponent(ActivityPreferenceComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
