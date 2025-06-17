import { Injectable } from '@angular/core';
import { CanActivate, ActivatedRouteSnapshot, Router } from '@angular/router';
import { JwtHelperService } from '@auth0/angular-jwt';

@Injectable({
  providedIn: 'root'
})
export class RegisterTokenGuard implements CanActivate {
  constructor(private router: Router, private jwtHelper: JwtHelperService) {}

  canActivate(route: ActivatedRouteSnapshot): boolean {
    const token = route.queryParamMap.get('token');
    if (!token) {
      this.router.navigate(['/unauthorized']);
      return false;
    }
   
    try {
      if (this.jwtHelper.isTokenExpired(token)) {
        this.router.navigate(['/unauthorized']);
        return false;
      }
      // Decode the token to check its purpose
      const decoded = this.jwtHelper.decodeToken(token);
      if (!decoded || decoded.purpose !== 'registration') {
        this.router.navigate(['/unauthorized']);
        return false;
      }
    } catch (error) {
      console.error('Token decoding failed:', error);
      this.router.navigate(['/unauthorized']);
      return false;
    }
    return true;
  }
}
