"""
Authentication Service

(Currently Local)

Will integrate Azure AD / OAuth later.
"""


class AuthService:

    def login(

        self,

        username,

        password,

    ):

        if username == "admin" and password == "admin":

            return True

        return False