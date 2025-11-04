from rest_framework.exceptions import APIException
from rest_framework import status

class MyCustomError(APIException):
    status_code = status.HTTP_401_UNAUTHORIZED
    default_detail = 'Email yoki Parol hato'
    default_code = 'invalid_credentials'

class ExceptionError(APIException):
    status_code = status.HTTP_400_BAD_REQUEST
    default_detail = 'Bad request'
    default_code = 'invalid_credentials'

class UsernotFoundError(APIException):
    status_code = status.HTTP_404_NOT_FOUND
    default_detail = 'User not found with this email'
    default_code = 'user_not_found'

class InValidError(APIException):
    status_code = status.HTTP_401_UNAUTHORIZED
    default_detail = 'InValid user Id'
    default_code = 'invalid_user_id'

class ValueErrorCheck(ValueError):
    status_code = status.HTTP_400_BAD_REQUEST
    default_detail = 'Value Error'
    default_code = ValueError
