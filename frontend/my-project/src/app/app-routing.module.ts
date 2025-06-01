import { NgModule } from "@angular/core"
import { RouterModule, type Routes } from "@angular/router"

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

const routes: Routes = [
  // Default redirect to student dashboard
  { path: "", redirectTo: "/student", pathMatch: "full" },

  // Student Routes
  { path: "student/", component: StudentDashboardComponent },
  { path: "student/preferences", component: FormPreferenceComponent },
  { path: "student/activities", component: ActivityPreferenceComponent },
  { path: "student/person-preference", component: PersonPreferenceComponent },
  { path: "student/assigned-activities", component: AssignedActivitiesComponent },

  // Professor Routes
  { path: "professor", component: ProfessorDashboardComponent },
  { path: "professor/create-activity", component: CreateActivityComponent },
  { path: "professor/calendar", component: ActivityCalendarComponent },

  // Wildcard route - must be last
  { path: "**", redirectTo: "/student" },
]

@NgModule({
  imports: [RouterModule.forRoot(routes, { enableTracing: false })],
  exports: [RouterModule],
})
export class AppRoutingModule {}
