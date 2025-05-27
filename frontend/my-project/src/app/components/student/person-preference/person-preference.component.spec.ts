import { ComponentFixture, TestBed } from '@angular/core/testing';

import { PersonPreferenceComponent } from './person-preference.component';

describe('PersonPreferenceComponent', () => {
  let component: PersonPreferenceComponent;
  let fixture: ComponentFixture<PersonPreferenceComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [PersonPreferenceComponent]
    })
    .compileComponents();

    fixture = TestBed.createComponent(PersonPreferenceComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
