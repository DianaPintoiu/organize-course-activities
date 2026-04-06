import { TestBed } from '@angular/core/testing';
import { CanActivateFn } from '@angular/router';

import { registerTokenGuard } from './register-token.guard';

describe('registerTokenGuard', () => {
  const executeGuard: CanActivateFn = (...guardParameters) => 
      TestBed.runInInjectionContext(() => registerTokenGuard(...guardParameters));

  beforeEach(() => {
    TestBed.configureTestingModule({});
  });

  it('should be created', () => {
    expect(executeGuard).toBeTruthy();
  });
});
