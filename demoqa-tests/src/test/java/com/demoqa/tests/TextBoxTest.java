package com.demoqa.tests;

import com.demoqa.base.BaseTest;
import com.demoqa.pages.TextBoxPage;
import org.testng.Assert;
import org.testng.annotations.Test;

public class TextBoxTest extends BaseTest {
    @Test
    public void submittedDetailsAreShown() {
        TextBoxPage page = new TextBoxPage(driver).open();
        page.submit("Test User", "test@example.com", "12 Main Street");
        Assert.assertTrue(page.resultName().contains("Test User"));
        Assert.assertTrue(page.resultEmail().contains("test@example.com"));
    }
}
