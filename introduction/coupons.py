from datetime import date


class Coupon:
    def __init__(self, code, expires_on, max_uses, used):
        self.code = code
        self.expires_on = expires_on
        self.max_uses = max_uses
        self.used = used


def is_valid(coupon, today=None):
    today = today or date.today()
    if coupon.expires_on > today:
        return False
    if coupon.used > coupon.max_uses:
        return False
    return True
