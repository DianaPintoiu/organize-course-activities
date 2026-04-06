from sqlalchemy.orm import Session, joinedload
from app.models.user_activities import UserActivities
from app.schemas.user_activities import AssignedUser, UserActivityCreate, UserActivityOut
from app.models.user import User

def create_user_activity(db: Session, ua: UserActivityCreate):
    db_ua = UserActivities(**ua.dict())
    db.add(db_ua)
    db.commit()
    db.refresh(db_ua)
    return db_ua

def get_user_activities_by_user_id(db: Session, user_id: int):
    user_activities = (
        db.query(UserActivities)
        .filter(UserActivities.user_id == user_id)
        .all()
    )

    output = []
    for ua in user_activities:
        # Find others assigned to the same activity & date
        group_users = (
            db.query(User)
            .join(UserActivities, User.user_id == UserActivities.user_id)
            .filter(
                UserActivities.activity_id == ua.activity_id,
                UserActivities.assigned_date == ua.assigned_date,
                User.user_id != user_id  # exclude current student
            )
            .all()
        )
        group_members = [
            AssignedUser(user_id=u.user_id, firstname=u.firstname, lastname=u.lastname)
            for u in group_users
        ]
        output.append(UserActivityOut(
            user_activities_id=ua.user_activities_id,
            activity_id=ua.activity_id,
            user_id=ua.user_id,
            assigned_date=ua.assigned_date,
            activity=ua.activity,
            group_members=group_members
        ))
    return output