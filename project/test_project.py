import unittest
from project import (
    Validate_email,
    validate_course_code,
    validate_password,
    validate_user_id,
    ValidationError
)


class TestValidators(unittest.TestCase):

    # ---------- Email Tests ----------

    def test_Validate_email_valid(self):
        valid_emails = [
            "student@harvard.edu",
            "john.doe@mit.edu",
            "abc123@cs50.edu",
            "first.last@school.edu"
        ]
        for email in valid_emails:
            try:
                Validate_email(email)
            except ValidationError:
                self.fail(f"Validate_email raised ValidationError unexpectedly for {email}")

    def test_Validate_email_invalid(self):
        invalid_emails = [
            "student@gmail.com",
            "user@edu",
            "noatsymbol.edu",
            "name@domain.com",
            "bad@domain.eduu",
            "@missingusername.edu"
        ]
        for email in invalid_emails:
            with self.assertRaises(ValidationError):
                Validate_email(email)

    # ---------- Course Code Tests ----------

    def test_validate_course_code_valid(self):
        valid_codes = [
            "CS101",
            "MATH205",
            "PHY110",
            "EE45G0".replace("G", ""),  # just ensuring uppercase + digits
            "BIO123"
        ]
        for code in valid_codes:
            try:
                validate_course_code(code)
            except ValidationError:
                self.fail(f"validate_course_code raised ValidationError unexpectedly for {code}")

    def test_validate_course_code_invalid(self):
        invalid_codes = [
            "CS10",        # too short
            "C101",        # not enough letters
            "MATH2050",    # too long
            "cs101",       # lowercase
            "BIO-101",     # symbol not allowed
            "ABC12X",      # non-digit at end
        ]
        for code in invalid_codes:
            with self.assertRaises(ValidationError):
                validate_course_code(code)

    # ---------- Password Tests ----------

    def test_validate_password_valid(self):
        valid_passwords = [
            "abc123",
            "Passw0rd",
            "hello1",
            "CS50project1",
            "Aa1aaa"
        ]
        for pw in valid_passwords:
            try:
                validate_password(pw)
            except ValidationError:
                self.fail(f"validate_password raised ValidationError unexpectedly for {pw}")

    def test_validate_password_invalid(self):
        invalid_passwords = [
            "short",       # too short
            "abcdef",      # letters only
            "123456",      # digits only
            "ab12",        # too short
            "",            # empty
            "!!!!!!",      # no letters/digits
        ]
        for pw in invalid_passwords:
            with self.assertRaises(ValidationError):
                validate_password(pw)

    # ---------- User ID Tests ----------

    def test_validate_user_id_valid(self):
        valid_ids = [
            "S1001",
            "S9999",
            "P1001",
            "P4321",
        ]
        for uid in valid_ids:
            try:
                validate_user_id(uid)
            except ValidationError:
                self.fail(f"validate_user_id raised ValidationError unexpectedly for {uid}")

    def test_validate_user_id_invalid(self):
        invalid_ids = [
            "X1001",   # wrong letter
            "S10A1",   # non-digit
            "S001",    # too short
            "PABCDE",  # not digits
            "student1",
            "",
            "  ",
        ]
        for uid in invalid_ids:
            with self.assertRaises(ValidationError):
                validate_user_id(uid)


if __name__ == "__main__":
    unittest.main()
