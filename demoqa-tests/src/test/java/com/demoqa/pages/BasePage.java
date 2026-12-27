package com.demoqa.pages;

import java.time.Duration;
import org.openqa.selenium.By;
import org.openqa.selenium.JavascriptExecutor;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.WebDriverWait;

public abstract class BasePage {
    private static final String BASE_URL = "https://demoqa.com";
    protected final WebDriver driver;
    protected final WebDriverWait wait;

    protected BasePage(WebDriver driver) {
        this.driver = driver;
        this.wait = new WebDriverWait(driver, Duration.ofSeconds(15));
    }

    protected void visit(String path) {
        driver.get(BASE_URL + path);
    }

    protected WebElement visible(By locator) {
        return wait.until(ExpectedConditions.visibilityOfElementLocated(locator));
    }

    /** Centres the element and removes the ad banner that can cover it. */
    protected WebElement scrolledTo(By locator) {
        WebElement element = visible(locator);
        ((JavascriptExecutor) driver).executeScript(
                "document.querySelectorAll('#fixedban, footer').forEach(e => e.remove());"
                        + "arguments[0].scrollIntoView({block: 'center'});", element);
        return element;
    }

    protected void click(By locator) {
        scrolledTo(locator);
        wait.until(ExpectedConditions.elementToBeClickable(locator)).click();
    }

    protected void type(By locator, String text) {
        WebElement element = scrolledTo(locator);
        element.clear();
        element.sendKeys(text);
    }

    protected String text(By locator) {
        return visible(locator).getText();
    }
}
