package com.demoqa.pages;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;

public class WebTablesPage extends BasePage {
    public WebTablesPage(WebDriver driver) { super(driver); }

    public WebTablesPage open() {
        visit("/webtables");
        return this;
    }

    public void addRecord(String first, String last, String email,
                          String age, String salary, String department) {
        click(By.id("addNewRecordButton"));
        type(By.id("firstName"), first);
        type(By.id("lastName"), last);
        type(By.id("userEmail"), email);
        type(By.id("age"), age);
        type(By.id("salary"), salary);
        type(By.id("department"), department);
        click(By.id("submit"));
    }

    public String searchRow(String email) {
        type(By.id("searchBox"), email);
        return text(By.xpath("//*[self::tr or @role='row'][contains(., '" + email + "')]"));
    }
}
