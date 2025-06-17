import { Routes } from "@angular/router"
import { AuthGuard } from "./guards/auth.guard"
import { RoleGuard } from "./guards/role.guard"
import { RegisterTokenGuard } from "./guards/register-token.guard"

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
import { CreatePreferencesComponent } from "./components/professor/create-preferences/create-preferences.component"
import { StudentsWithNoPreferencesComponent } from "./components/professor/students-with-no-preferences/students-with-no-preferences.component"
import { AddStudentsComponent } from "./components/professor/add-students/add-students.component"

// Admin Components
import { AdminComponent } from "./components/admin/admin.component"

// Authentication Components
import { LoginComponent } from "./components/auth/login/login.component"
import { RegisterComponent } from "./components/auth/register/register.component"
import { ForgotPasswordComponent } from './components/auth/forgot-password/forgot-password.component';
import { LogoutComponent } from "./components/auth/logout/logout.component"
import { UnauthorizedComponent } from "./components/unauthorized/unauthorized.component"


export const routes: Routes = [
  // Default redirect to student dashboard
  { path: "", redirectTo: "/login", pathMatch: "full" },

  // Authentication Routes
  { path: 'forgot-password', component: ForgotPasswordComponent },
  { path: 'reset-password', loadComponent: () => import('./components/auth/reset-password/reset-password.component').then(m => m.ResetPasswordComponent) },
  { path: 'login', component: LoginComponent },
  { path: 'register', component: RegisterComponent, canActivate: [RegisterTokenGuard] },
  { path: 'logout', component: LogoutComponent },
  { path: 'unauthorized', component: UnauthorizedComponent },

  // admin Routes
  { path: 'admin', component: AdminComponent, canActivate: [RoleGuard], data: { roles: ['admin'] } },
  
  // Student Routes
  { path: "student", component: StudentDashboardComponent, canActivate: [AuthGuard, RoleGuard], data: { roles: ['student'] } },
  { path: "student/preferences", component: FormPreferenceComponent },
  { path: "student/activities", component: ActivityPreferenceComponent },
  { path: "student/person-preference", component: PersonPreferenceComponent },
  { path: "student/assigned-activities", component: AssignedActivitiesComponent },

  // Professor Routes
  { path: "professor", component: ProfessorDashboardComponent, canActivate: [AuthGuard, RoleGuard], data: { roles: ['ta', 'professor'] } },
  { path: "professor/create-activity", component: CreateActivityComponent },
  { path: "professor/create-preferences", component: CreatePreferencesComponent },
  { path: "professor/calendar", component: ActivityCalendarComponent },
  { path: "professor/add-students", component: AddStudentsComponent },
  { path: "professor/students-with-no-preferences", component: StudentsWithNoPreferencesComponent},

  // Wildcard route - must be last
  { path: '**', redirectTo: 'login' },


]
