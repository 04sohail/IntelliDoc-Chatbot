from app.models.base import ActiveRecord
from peewee import (
    CharField,  BooleanField, DateTimeField, BigAutoField, SQL
)
from datetime import datetime, date, timedelta
from pytz import UTC
from app.utils.password_utils import PasswordUtils
import random

class User(ActiveRecord):
    id = BigAutoField(primary_key=True, index=True)
    email = CharField(unique=True, index=True)
    password = CharField()
    first_name = CharField()
    last_name = CharField(null=True)
    email_verified = BooleanField(constraints=[SQL("DEFAULT false")])
    otp = CharField(null=True)
    otp_expire_at = DateTimeField(null=True)

    def generate_otp(self):
        self.otp = "".join(random.choices("0123456789", k=6))
        self.otp_expire_at = datetime.now(UTC) + timedelta(minutes=15)
        self.save()
        return self

    def match_password(self, password: str) -> bool:
        return PasswordUtils.verify_password(password, self.password)

    @staticmethod
    def authenticate(email: str, password: str):
        user = User.get_or_none(email=email, status=1)
        if not user or not user.match_password(password):
            return False
        return user

    def is_otp_expired(self) -> bool:
        if not self.otp_expire_at:
            return True
        expire_at = self.otp_expire_at.astimezone(UTC) if self.otp_expire_at.tzinfo else self.otp_expire_at
        return datetime.utcnow() > expire_at

    class Meta:
        table_name = "users"
