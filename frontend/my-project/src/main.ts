function syncLocalStorageWithCookies(): void {
  const cookieMarker = 'cookie_marker';
  const cookieExists = document.cookie.split('; ').some(c => c.startsWith(`${cookieMarker}=`));

  if (!cookieExists) {
    localStorage.clear();
    document.cookie = `${cookieMarker}=1; path=/; max-age=31536000`; // valid for 1 year
  }
}

syncLocalStorageWithCookies();

import { bootstrapApplication } from "@angular/platform-browser";
import { provideRouter } from "@angular/router";
import { provideHttpClient } from "@angular/common/http";
import { provideAnimations } from "@angular/platform-browser/animations";
import { importProvidersFrom } from "@angular/core";
import { ReactiveFormsModule, FormsModule } from "@angular/forms";
import { DragDropModule } from "@angular/cdk/drag-drop";
import { JwtModule } from "@auth0/angular-jwt";

import { AppComponent } from "./app/app.component";
import { routes } from "./app/app.routes";

export function jwtOptionsFactory() {
  return {
    tokenGetter: () => localStorage.getItem("access_token"),
    allowedDomains: ["localhost:8000"],         // ajustează domeniul backend-ului tău
    disallowedRoutes: ["localhost:8000/auth/login"]
  };
}

bootstrapApplication(AppComponent, {
  providers: [
    provideRouter(routes),
    provideHttpClient(),
    provideAnimations(),
    importProvidersFrom(
      ReactiveFormsModule,
      FormsModule,
      DragDropModule,
      JwtModule.forRoot({
        config: jwtOptionsFactory()
      })
    )
  ]
}).catch(err => console.error(err));
