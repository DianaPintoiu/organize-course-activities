function syncLocalStorageWithCookies(): void {
  const cookieMarker = 'cookie_marker';
  const cookieExists = document.cookie.split('; ').some(c => c.startsWith(`${cookieMarker}=`));

  if (!cookieExists) {
    localStorage.clear();
    document.cookie = `${cookieMarker}=1; path=/; max-age=31536000`; // valid for 1 year
  }
}

syncLocalStorageWithCookies();
import './app/services/auth.service';
import { bootstrapApplication } from "@angular/platform-browser"
import { provideRouter } from "@angular/router"
import { provideHttpClient } from "@angular/common/http"
import { provideAnimations } from "@angular/platform-browser/animations"
import { importProvidersFrom } from "@angular/core"
import { ReactiveFormsModule, FormsModule } from "@angular/forms"
import { DragDropModule } from "@angular/cdk/drag-drop"

import { AppComponent } from "./app/app.component"
import { routes } from "./app/app.routes"

bootstrapApplication(AppComponent, {
  providers: [
    provideRouter(routes),
    provideHttpClient(),
    provideAnimations(),
    importProvidersFrom(ReactiveFormsModule, FormsModule, DragDropModule),
  ],
}).catch((err) => console.error(err))
