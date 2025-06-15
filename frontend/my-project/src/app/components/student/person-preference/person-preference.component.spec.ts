import { ComponentFixture, TestBed } from '@angular/core/testing';

import { PersonPreferenceComponent } from './person-preference.component';
import { provideHttpClientTesting } from '@angular/common/http/testing';
import { provideHttpClient } from '@angular/common/http';
describe('PersonPreferenceComponent', () => {
  let component: PersonPreferenceComponent;
  let fixture: ComponentFixture<PersonPreferenceComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [PersonPreferenceComponent],
      providers: [
        provideHttpClient(),
        provideHttpClientTesting()
      ]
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
