import { TestBed } from '@angular/core/testing';
import { RoleGuard } from './role.guard';
import { Router } from '@angular/router';
import { AuthService } from '../services/auth.service';
import { ActivatedRouteSnapshot } from '@angular/router';

describe('RoleGuard', () => {
  let guard: RoleGuard;
  let mockRouter: jasmine.SpyObj<Router>;
  let mockAuthService: jasmine.SpyObj<AuthService>;

  beforeEach(() => {
    mockRouter = jasmine.createSpyObj('Router', ['navigate']);
    mockAuthService = jasmine.createSpyObj('AuthService', ['getRole']);

    TestBed.configureTestingModule({
      providers: [
        RoleGuard,
        { provide: Router, useValue: mockRouter },
        { provide: AuthService, useValue: mockAuthService },
      ],
    });

    guard = TestBed.inject(RoleGuard);
  });

  it('should be created', () => {
    expect(guard).toBeTruthy();
  });

  it('should allow activation if user role matches expected roles', () => {
    const route = new ActivatedRouteSnapshot();
    (route as any).data = { roles: ['admin'] };
    mockAuthService.getRole.and.returnValue('admin');

    const result = guard.canActivate(route);
    expect(result).toBeTrue();
  });

  it('should block activation and redirect if role does not match', () => {
    const route = new ActivatedRouteSnapshot();
    (route as any).data = { roles: ['admin'] };
    mockAuthService.getRole.and.returnValue('user');

    const result = guard.canActivate(route);
    expect(result).toBeFalse();
    expect(mockRouter.navigate).toHaveBeenCalledWith(['/unauthorized']);
  });
});
