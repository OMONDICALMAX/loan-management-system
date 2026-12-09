
from datetime import datetime, timezone

from app.extensions import db


class LoanPayment(db.Model):
    __tablename__ = "loan_payments"

    __table_args__ = (
        db.CheckConstraint(
            "amount > 0",
            name="ck_loan_payments_amount_positive",
        ),
        db.CheckConstraint(
            "payment_channel IN ('stk_push', 'paybill')",
            name="ck_loan_payments_valid_channel",
        ),
        db.CheckConstraint(
            "matching_status IN ('matched', 'unmatched')",
            name="ck_loan_payments_valid_matching_status",
        ),
        db.CheckConstraint(
           "(matching_status = 'matched' "
           "AND customer_id IS NOT NULL "
           "AND loan_id IS NOT NULL) "
           "OR "
           "(matching_status = 'unmatched' "
           "AND loan_id IS NULL)",
           name="ck_loan_payments_matching_relationships",
        ),
    )

    id = db.Column(db.Integer, primary_key=True)

    # Nullable because a verified payment may have an invalid reference.
    customer_id = db.Column(
        db.Integer,
        db.ForeignKey("customers.id"),
        nullable=True,
    )

    loan_id = db.Column(
        db.Integer,
        db.ForeignKey("loans.id"),
        nullable=True,
    )

    payment_request_id = db.Column(
        db.Integer,
        db.ForeignKey("payment_requests.id"),
        nullable=True,
        unique=True,
    )

    customer = db.relationship("Customer")
    loan = db.relationship("Loan")
    payment_request = db.relationship("PaymentRequest")

    provider = db.Column(
        db.String(20),
        nullable=False,
        default="daraja",
    )

    payment_channel = db.Column(db.String(20), nullable=False)

    # Unique M-Pesa receipt number prevents duplicate transaction records.
    provider_transaction_id = db.Column(
        db.String(100),
        nullable=False,
        unique=True,
    )

    amount = db.Column(db.Numeric(12, 2), nullable=False)

    phone_number = db.Column(db.String(20), nullable=True)

    # For PayBill, this is the national ID supplied by the customer.
    account_reference = db.Column(db.String(50), nullable=False)

    received_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
    )

    confirmed_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
    )

    matching_status = db.Column(
        db.String(20),
        nullable=False,
        default="unmatched",
    )

    unmatched_reason = db.Column(db.Text, nullable=True)

    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )

    def __repr__(self):
        return (
            f"<LoanPayment {self.provider_transaction_id}: "
            f"{self.amount}>"
        )
