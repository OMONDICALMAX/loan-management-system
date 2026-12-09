
from datetime import datetime, timezone

from app.extensions import db


class PaymentRequest(db.Model):
    __tablename__ = "payment_requests"

    __table_args__ = (
        db.CheckConstraint(
            "amount > 0",
            name="ck_payment_requests_amount_positive",
        ),
        db.CheckConstraint(
            "status IN ('pending', 'completed', 'failed', 'expired')",
            name="ck_payment_requests_valid_status",
        ),
    )

    id = db.Column(db.Integer, primary_key=True)

    customer_id = db.Column(
        db.Integer,
        db.ForeignKey("customers.id"),
        nullable=False,
    )

    loan_id = db.Column(
        db.Integer,
        db.ForeignKey("loans.id"),
        nullable=False,
    )

    customer = db.relationship("Customer")
    loan = db.relationship("Loan")

    phone_number = db.Column(db.String(20), nullable=False)

    amount = db.Column(db.Numeric(12, 2), nullable=False)

    # Snapshot of the customer's national ID used as the reference.
    account_reference = db.Column(db.String(50), nullable=False)

    merchant_request_id = db.Column(
        db.String(100),
        nullable=True,
        unique=True,
    )

    checkout_request_id = db.Column(
        db.String(100),
        nullable=True,
        unique=True,
    )

    status = db.Column(
        db.String(20),
        nullable=False,
        default="pending",
    )

    result_code = db.Column(db.String(50), nullable=True)
    result_description = db.Column(db.Text, nullable=True)

    responded_at = db.Column(
        db.DateTime(timezone=True),
        nullable=True,
    )

    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )

    updated_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    def __repr__(self):
        return f"<PaymentRequest {self.id}: {self.status}>"
