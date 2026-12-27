package com.demoqa.pages;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;

public class LoginPage extends BasePage {
    public LoginPage(WebDriver driver) { super(driver); }

    public LoginPage open() {
        visit("/login");
        return this;
    }

    public String loginExpectingError(String user, String password) {
        type(By.id("userName"), user);
        type(By.id("password"), password);
        click(By.id("login"));
        return text(By.id("name")); // the error message element
    }
}
