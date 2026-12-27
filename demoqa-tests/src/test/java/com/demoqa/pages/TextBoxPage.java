package com.demoqa.pages;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;

public class TextBoxPage extends BasePage {
    public TextBoxPage(WebDriver driver) { super(driver); }

    public TextBoxPage open() {
        visit("/text-box");
        return this;
    }

    public void submit(String name, String email, String address) {
        type(By.id("userName"), name);
        type(By.id("userEmail"), email);
        type(By.id("currentAddress"), address);
        click(By.id("submit"));
    }

    public String resultName() { return text(By.id("name")); }

    public String resultEmail() { return text(By.id("email")); }
}
