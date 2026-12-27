package com.demoqa.tests;

import com.demoqa.base.BaseTest;
import com.demoqa.pages.ButtonsPage;
import org.testng.Assert;
import org.testng.annotations.Test;

public class ButtonsTest extends BaseTest {
    @Test
    public void eachClickTypeShowsItsMessage() {
        ButtonsPage page = new ButtonsPage(driver).open();
        Assert.assertEquals(page.doubleClick(), "You have done a double click");
        Assert.assertEquals(page.rightClick(), "You have done a right click");
        Assert.assertEquals(page.singleClick(), "You have done a dynamic click");
    }
}
