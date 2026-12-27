package com.demoqa.tests;

import com.demoqa.base.BaseTest;
import com.demoqa.pages.LoginPage;
import org.testng.Assert;
import org.testng.annotations.Test;

public class LoginTest extends BaseTest {
    @Test
    public void wrongCredentialsAreRejected() {
        String error = new LoginPage(driver).open()
                .loginExpectingError("no_such_user", "Wrong@12345");
        Assert.assertEquals(error, "Invalid username or password!");
    }
}
