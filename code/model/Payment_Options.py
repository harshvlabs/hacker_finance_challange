class PaymentOptionsToConsider:
    def __init__(self, payment_option_id, request_id,payment_method,payment_amount,number_of_payments,first_payment_date,payment_frequency_days,financing_fee,total_payable_amount
):
        self.payment_option_id = payment_option_id
        self.request_id = request_id
        self.payment_method = payment_method
        self.payment_amount = payment_amount
        self.number_of_payments = number_of_payments
        self.first_payment_date = first_payment_date
        self.payment_frequency_days = payment_frequency_days
        self.financing_fee = financing_fee
        self.total_payable_amount = total_payable_amount

    def __repr__(self):
        return f"PaymentOptionsToConsider(payment_option_id={self.payment_option_id}, request_id={self.request_id}, payment_method={self.payment_method}, payment_amount={self.payment_amount})"