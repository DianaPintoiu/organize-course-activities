import { NgModule } from "@angular/core"
import { BrowserModule } from "@angular/platform-browser"
import { ReactiveFormsModule, FormsModule } from "@angular/forms"
import { HttpClientModule } from "@angular/common/http"
import { BrowserAnimationsModule } from "@angular/platform-browser/animations"
import { DragDropModule } from "@angular/cdk/drag-drop"
import { RouterModule } from "@angular/router"

import { AppRoutingModule } from "./app-routing.module"
import { AppComponent } from "./app.component"

// Student Components
import { StudentDashboardComponent } from "./components/student/student-dashboard/student-dashboard.component"
import { FormPreferenceComponent } from "./components/student/form-preference/form-preference.component"
import { ActivityPreferenceComponent } from "./components/student/activity-preference/activity-preference.component"
import { PersonPreferenceComponent } from "./components/student/person-preference/person-preference.component"
import { AssignedActivitiesComponent } from "./components/student/assigned-activities/assigned-activities.component"

// Professor Components
import { ProfessorDashboardComponent } from "./components/professor/professor-dashboard/professor-dashboard.component"
import { CreateActivityComponent } from "./components/professor/create-activity/create-activity.component"
import { ActivityCalendarComponent } from "./components/professor/activity-calendar/activity-calendar.component"

// Shared Components
import { ConfirmDialogComponent } from "./components/shared/confirm-dialog/confirm-dialog.component"

@NgModule({
  declarations: [
    AppComponent,
    StudentDashboardComponent,
    FormPreferenceComponent,
    ActivityPreferenceComponent,
    PersonPreferenceComponent,
    AssignedActivitiesComponent,
    ProfessorDashboardComponent,
    CreateActivityComponent,
    ActivityCalendarComponent,
    ConfirmDialogComponent,
  ],
  imports: [
    BrowserModule,
    AppRoutingModule,
    ReactiveFormsModule,
    FormsModule,
    HttpClientModule,
    BrowserAnimationsModule,
    DragDropModule,
    RouterModule,
  ],
  providers: [],
  bootstrap: [AppComponent],
})
export class AppModule {}
