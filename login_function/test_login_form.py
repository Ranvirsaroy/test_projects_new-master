import pytest
from login_form import LoginForm

#a fresh form each test
@pytest.fixture
def form(self):
    return LoginForm()

#setup the parameterized test for the email validation
@pytest.mark.parametrize("email", [
"email@example.com",
"23425Sharon@example.com",
"user@test.com",
"johndoe@example.com",
"jane_doe@example.com",
"first.last@company.io",
"alpha.beta@education.com",
"test-user@service.com",
"user+tag@example.com",
"simple@example.com",
"customer.support@example.com",
"dev_team@example.com",


])
#positive test case
def test_valid_email(form, email):
    assert LoginForm.validate_email(form ,email) is True

#def test_valid_email(form, email):
   # assert LoginForm.validate_email(form ,email) is False


   @pytest.mark.parametrize("email", [
       "dkdkeeorofkfdkdd.com",
       "#############",
       "-__-_-",
       
   ])