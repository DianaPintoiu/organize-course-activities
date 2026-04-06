import { ComponentFixture, TestBed } from '@angular/core/testing';

import { FormPreferenceComponent } from './form-preference.component';
import { provideHttpClientTesting } from '@angular/common/http/testing';
import { provideHttpClient } from '@angular/common/http';
describe('FormPreferenceComponent', () => {
  let component: FormPreferenceComponent;
  let fixture: ComponentFixture<FormPreferenceComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [FormPreferenceComponent]
      , providers: [
        provideHttpClient(),
        provideHttpClientTesting()
      ]
    })
    .compileComponents();

    fixture = TestBed.createComponent(FormPreferenceComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
