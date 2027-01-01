from .base_dao import BaseDAO
from ..models import User
from ..utility.data_validator import DataValidator

class UserDAO(BaseDAO):

    def get_unique_key(self):
        return "login_id"

    def get_model(self):
        return User

    def get_label(self):
        return " login Id "

    def get_where_clause(self, query, params):
        firstName = params.get("first_name", "")
        lastName = params.get("last_name", "")


        if DataValidator.is_not_null(firstName):
            query = query.filter(first_name__istartswith=firstName)
        if DataValidator.is_not_null(lastName):
            query = query.filter(last_name__istartswith=lastName)

        return query

    # def get_where_clause(self, query, params):
    #     value = params.get("last_name", "")
    #
    #     if DataValidator.is_not_null(value):
    #         query = query.filter(last_name__istartswith=value)
    #     return query

