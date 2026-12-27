package com.demoqa.tests;

import com.demoqa.base.BaseTest;
import com.demoqa.pages.WebTablesPage;
import org.testng.Assert;
import org.testng.annotations.Test;

public class WebTablesTest extends BaseTest {
    @Test
    public void newRecordCanBeFound() {
        WebTablesPage page = new WebTablesPage(driver).open();
        page.addRecord("Asha", "Patil", "asha@example.com", "30", "50000", "QA");
        String row = page.searchRow("asha@example.com");
        Assert.assertTrue(row.contains("Asha"));
        Assert.assertTrue(row.contains("QA"));
    }
}
