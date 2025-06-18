from openpyxl import Workbook
from openpyxl.utils import get_column_letter
from pytest import Session
from app.models.user import User
from app.models.activity import Activities
from collections import defaultdict
from app.models.user_activities import UserActivities


def export_assignments_to_excel(db: Session, filepath: str = "assigned_activities.xlsx"):
    wb = Workbook()

    # Main sheet for courses
    course_ws = wb.active
    course_ws.title = "Course"
    course_ws.append(["Date & Hour", "Activity Name", "Duration", "Assigned Students"])

    # Other sheets for labs (one per teaching assistant)
    lab_sheets = {}

    # Gather user activities
    user_activities = db.query(UserActivities).all()
    data_map = defaultdict(list)  # key: (activity_id, assigned_date), value: [user_id...]

    for ua in user_activities:
        data_map[(ua.activity_id, ua.assigned_date)].append(ua.user_id)

    records_by_sheet = defaultdict(list)

    for (aid, dt), user_ids in data_map.items():
        activity = db.query(Activities).filter_by(activity_id=aid).first()
        users = db.query(User).filter(User.user_id.in_(user_ids)).all()
        full_names = ", ".join(f"{u.firstname} {u.lastname}" for u in users)

        row = (dt, activity.name, activity.duration, full_names)

        if activity.type == "curs":
            records_by_sheet["Courses"].append(row)
        elif activity.type == "lab":
            ta = db.query(User).filter_by(user_id=activity.teaching_assistant).first()
            ta_name = f"{ta.firstname} {ta.lastname}" if ta else f"TA_{activity.teaching_assistant}"
            records_by_sheet[ta_name].append(row)

    # Sort and write data
    for sheet_name, records in records_by_sheet.items():
        if sheet_name == "Courses":
            ws = course_ws
        else:
            ws = wb.create_sheet(title=sheet_name)
            ws.append(["Date & Hour", "Activity Name", "Duration", "Assigned Students"])

        # Sort by date
        records.sort(key=lambda x: x[0])
        for row in records:
            ws.append([row[0].strftime("%Y-%m-%d %H:%M"), row[1], row[2], row[3]])

        # Auto-resize columns
        for col in ws.columns:
            max_length = max(len(str(cell.value)) if cell.value else 0 for cell in col)
            ws.column_dimensions[get_column_letter(col[0].column)].width = max_length + 2

    wb.save(filepath)
    print(f"📁 Excel file saved to {filepath}")
