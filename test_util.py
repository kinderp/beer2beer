import unittest
from datetime import date, datetime, timedelta, timezone

from util.util import Util


class AccountTTLTests(unittest.TestCase):
    def test_login_date_across_leap_day(self):
        last_login = date(2024, 2, 1)
        self.assertIs(Util.is_ttl_expired(last_login, date(2024, 3, 1)), False)
        self.assertIs(Util.is_ttl_expired(last_login, date(2024, 3, 2)), True)

    def test_login_time_at_expiration(self):
        last_login = datetime(2024, 5, 1, 12)
        expiry = last_login + timedelta(days=30)
        before = expiry - timedelta(microseconds=1)
        self.assertIs(Util.is_ttl_expired(last_login, before), False)
        self.assertIs(Util.is_ttl_expired(last_login, expiry), True)
        self.assertIs(Util.is_ttl_expired(last_login, expiry + timedelta(days=1)), True)

    def test_default_clock(self):
        now = datetime.now(timezone.utc)
        self.assertIs(Util.is_ttl_expired(now), False)
        self.assertIs(Util.is_ttl_expired(now - timedelta(days=31)), True)
