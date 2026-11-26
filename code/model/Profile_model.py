from .Financial_Event import FinancialEvent

class Profile:
    from .Profile_model import FinancialEvent
    def __init__(self, user_id, home_currency, current_available_balance, minimum_balance_to_keep, financial_priorities, expense_categories_to_protect, expense_categories_user_is_willing_to_reduce, expense_categories_user_is_willing_to_stop, payment_methods_user_will_consider, max_installment_months):
        self.user_id = user_id
        self.home_currency = home_currency
        self.current_available_balance = current_available_balance
        self.minimum_balance_to_keep = minimum_balance_to_keep
        self.financial_priorities = financial_priorities
        self.expense_categories_to_protect = expense_categories_to_protect
        self.expense_categories_user_is_willing_to_reduce = expense_categories_user_is_willing_to_reduce
        self.expense_categories_user_is_willing_to_stop = expense_categories_user_is_willing_to_stop
        self.payment_methods_user_will_consider = payment_methods_user_will_consider
        self.max_installment_months = max_installment_months
        self.events = list[FinancialEvent]()

    def __repr__(self):
        return f"Profile(user_id={self.user_id}, home_currency={self.home_currency}, current_available_balance={self.current_available_balance}, minimum_balance_to_keep={self.minimum_balance_to_keep})"


