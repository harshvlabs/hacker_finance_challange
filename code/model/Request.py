from .Payment_Options import PaymentOptionsToConsider

class Request_to_buy:
    def __init__(self, request_id, user_id, request_date, request_type, requested_amount, desired_completion_date, allows_partial_payment, request_text):
        self.request_id = request_id
        self.user_id = user_id
        self.request_date = request_date
        self.request_type = request_type
        self.requested_amount = requested_amount
        self.desired_completion_date = desired_completion_date
        self.allows_partial_payment = allows_partial_payment
        self.request_text = request_text
        self.payment_options_available = list[PaymentOptionsToConsider]()

    def __repr__(self):
        return f"Request_to_buy(request_id={self.request_id}, user_id={self.user_id}, request_date={self.request_date}, request_type={self.request_type}, requested_amount={self.requested_amount}, desired_completion_date={self.desired_completion_date}, allows_partial_payment={self.allows_partial_payment}, request_text={self.request_text})"