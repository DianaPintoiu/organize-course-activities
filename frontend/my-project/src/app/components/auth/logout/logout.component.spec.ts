import { TestBed } from '@angular/core/testing';
import { LogoutComponent } from './logout.component';
import { provideHttpClient } from '@angular/common/http';
import { provideHttpClientTesting } from '@angular/common/http/testing';

describe('LogoutComponent', () => {
  beforeEach(() => {
    TestBed.configureTestingModule({
      imports: [LogoutComponent],
      providers: [provideHttpClient(), provideHttpClientTesting()],
    });
  });

  it('should create', () => {
    const fixture = TestBed.createComponent(LogoutComponent);
    const component = fixture.componentInstance;
    expect(component).toBeTruthy();
  });
});
