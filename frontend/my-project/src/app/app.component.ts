import { Component } from "@angular/core"
import { RouterOutlet, RouterLink, RouterLinkActive } from "@angular/router"
import { CommonModule } from "@angular/common"
import { Router, NavigationEnd } from "@angular/router"
import { filter } from "rxjs/operators"

@Component({
  selector: "app-root",
  standalone: true,
  imports: [CommonModule, RouterOutlet, RouterLink, RouterLinkActive],
  templateUrl: "./app.component.html",
  styleUrls: ["./app.component.css"],
})
export class AppComponent {
  title = "Activity Reservation Platform"
  currentRoute: string = "";
  showSidebar: boolean = false;
  role: string | null = null;

  constructor(private router: Router) {
    this.router.events
      .pipe(filter(event => event instanceof NavigationEnd))
      .subscribe((event: NavigationEnd) => {
        this.currentRoute = event.urlAfterRedirects;
        this.role = localStorage.getItem('userRole');  // Get role from localStorage
      });
  }

  get showLogout(): boolean {
    const hiddenRoutes = ['/login', '/register', '/forgot-password', '/reset-password'];
    return !hiddenRoutes.includes(this.currentRoute);
  }

  get canShowSidebar(): boolean {
    return this.role === "professor" || this.role === "ta";
  }

  toggleSidebar(): void {
    this.showSidebar = !this.showSidebar;
  }
}
