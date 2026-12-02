| TC_ID | Type | Scenario | Steps | Expected Result |
| :--- | :--- | :--- | :--- | :--- |
| TC_01 | Positive | Valid login | Enter `standard_user` & `secret_sauce`, click Login | Redirected to `/inventory.html` |
| TC_02 | Negative | Wrong password | Enter `standard_user` & `wrong_pass`, click Login | Error message shown |
| TC_03 | Negative | Blank username | Leave username empty, click Login | Username required error shown |
| TC_04 | Boundary | Long input (150 chars) | Enter 150-char string in both fields, click Login | Clean error message, no crash |