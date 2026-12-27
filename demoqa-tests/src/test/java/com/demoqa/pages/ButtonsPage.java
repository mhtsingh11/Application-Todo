package com.demoqa.pages;

import java.time.Duration;
import java.util.function.Consumer;
import org.openqa.selenium.By;
import org.openqa.selenium.ElementClickInterceptedException;
import org.openqa.selenium.JavascriptExecutor;
import org.openqa.selenium.StaleElementReferenceException;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.interactions.Actions;
import org.openqa.selenium.support.ui.WebDriverWait;

public class ButtonsPage extends BasePage {
    public ButtonsPage(WebDriver driver) { super(driver); }

    public ButtonsPage open() {
        visit("/buttons");
        return this;
    }

    public String doubleClick() {
        return clickUntilShown(By.id("doubleClickBtn"), By.id("doubleClickMessage"),
                button -> new Actions(driver).doubleClick(button).perform());
    }

    public String rightClick() {
        return clickUntilShown(By.id("rightClickBtn"), By.id("rightClickMessage"),
                button -> new Actions(driver).contextClick(button).perform());
    }

    public String singleClick() {
        return clickUntilShown(By.xpath("//button[normalize-space()='Click Me']"),
                By.id("dynamicClickMessage"), WebElement::click);
    }

    /** Repeats the click until its message appears, clearing ads before each try. */
    private String clickUntilShown(By button, By message, Consumer<WebElement> action) {
        return new WebDriverWait(driver, Duration.ofSeconds(15))
                .ignoring(StaleElementReferenceException.class)
                .ignoring(ElementClickInterceptedException.class)
                .until(d -> {
            ((JavascriptExecutor) d).executeScript(
                    "document.querySelectorAll('iframe, #adplus-anchor').forEach(e => e.remove());");
            action.accept(scrolledTo(button));
            return d.findElements(message).stream()
                    .filter(WebElement::isDisplayed)
                    .map(WebElement::getText)
                    .findFirst()
                    .orElse(null);
        });
    }
}
