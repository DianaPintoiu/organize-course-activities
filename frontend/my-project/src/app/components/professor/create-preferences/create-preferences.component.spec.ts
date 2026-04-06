import { ComponentFixture, TestBed } from '@angular/core/testing';
import { CreatePreferencesComponent } from './create-preferences.component';
import { provideHttpClient } from '@angular/common/http';
import { provideHttpClientTesting } from '@angular/common/http/testing';
import { RouterTestingModule } from '@angular/router/testing';

describe('CreatePreferencesComponent', () => {
  let component: CreatePreferencesComponent;
  let fixture: ComponentFixture<CreatePreferencesComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [CreatePreferencesComponent, RouterTestingModule],
      providers: [
        provideHttpClient(),
        provideHttpClientTesting()
      ]
    }).compileComponents();

    fixture = TestBed.createComponent(CreatePreferencesComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
