from datetime import datetime, timezone

from app.extensions import db


class PaymentAllocation(db.Model):
    __tablename__ = "payment_allocations"

    __table_args__ = (
        db.CheckConstraint(
            "amount > 0",
            name="ck_payment_allocations_amount_positive",
        ),
        db.CheckConstraint(
            "allocation_type IN ("
            "'penalty', "
            "'processing_fee', "
            "'transaction_cost', "
            "'insurance', "
            "'interest', "
            "'principal'"
            ")",
            name="ck_payment_allocations_valid_type",
        ),
        db.CheckConstraint(
            "(allocation_type = 'penalty' AND installment_id IS NULL) "
            "OR "
            "(allocation_type != 'penalty' AND installment_id IS NOT NULL)",
            name="ck_payment_allocations_installment_relationship",
        ),
    )

    id = db.Column(db.Integer, primary_key=True)

    payment_id = db.Column(
        db.Integer,
        db.ForeignKey("loan_payments.id"),
        nullable=False,
    )

    installment_id = db.Column(
        db.Integer,
        db.ForeignKey("loan_installments.id"),
        nullable=True,
    )

    payment = db.relationship("LoanPayment")
    installment = db.relationship("LoanInstallment")

    allocation_type = db.Column(
        db.String(30),
        nullable=False,
    )

    amount = db.Column(
        db.Numeric(12, 2),
        nullable=False,
    )

    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )

    def __repr__(self):
        return (
            f"<PaymentAllocation {self.allocation_type}: "
            f"{self.amount} for Payment {self.payment_id}>"
        )
