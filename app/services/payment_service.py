class PaymentService:
    @staticmethod
    def process_test_payment(patient_id, amount):
        """Mock payment processor."""
        # Integrate with Stripe/PayPal here later
        return {
            "status": "success",
            "transaction_id": "TXN_MOCK_12345",
            "amount": amount
        }