import java.time.Duration;
import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.chrome.ChromeDriver;
import org.openqa.selenium.edge.EdgeDriver;
import org.openqa.selenium.firefox.FirefoxDriver;
import org.testng.Assert;
import org.testng.annotations.*;

import io.github.bonigarcia.wdm.WebDriverManager;

public class GuviAutomationTest {

    WebDriver driver;

    //********************** SETUP ************************//

    @Parameters("browser")
    @BeforeMethod
    public void setup(@Optional("chrome") String browser) {

        if (browser.equalsIgnoreCase("chrome")) {
            WebDriverManager.chromedriver().setup();
            driver = new ChromeDriver();
        }

        else if (browser.equalsIgnoreCase("firefox")) {
            WebDriverManager.firefoxdriver().setup();
            driver = new FirefoxDriver();
        }

        else if (browser.equalsIgnoreCase("edge")) {
            WebDriverManager.edgedriver().setup();
            driver = new EdgeDriver();
        }

        driver.manage().window().maximize();
        driver.manage().timeouts().implicitlyWait(Duration.ofSeconds(10));

        driver.get("https://www.v2.guvi.in");

        System.out.println("Browser Launched Successfully");
    }

    //********************** TEST CASE 1 ************************//

    @Test(priority = 1)
    public void verifyURL() {

        String expected = "https://www.v2.guvi.in/";
        String actual = driver.getCurrentUrl();

        System.out.println("Current URL : " + actual);

        Assert.assertEquals(actual, expected);

        System.out.println("Test Case 1 Passed");
    }

    //********************** TEST CASE 2 ************************//

    @Test(priority = 2)
    public void verifyTitle() {

        String expectedTitle = "GUVI | Learn to code in your native language";
        String actualTitle = driver.getTitle();

        System.out.println(actualTitle);

        Assert.assertEquals(actualTitle, expectedTitle);

        System.out.println("Test Case 2 Passed");
    }

    //********************** TEST CASE 3 ************************//

    @Test(priority = 3)
    public void verifyLoginButton() {

        WebElement login = driver.findElement(By.xpath("//a[contains(text(),'Login')]"));

        Assert.assertTrue(login.isDisplayed());

        Assert.assertTrue(login.isEnabled());

        login.click();

        Assert.assertTrue(driver.getCurrentUrl().contains("login"));

        System.out.println("Login Button Verified");
    }

    //********************** TEST CASE 4 ************************//

    @Test(priority = 4)
    public void verifySignUpButton() {

        WebElement signup = driver.findElement(By.xpath("//a[contains(text(),'Sign Up')]"));

        Assert.assertTrue(signup.isDisplayed());

        Assert.assertTrue(signup.isEnabled());

        signup.click();

        Assert.assertEquals(driver.getCurrentUrl(),
                "https://www.v2.guvi.in/register/");

        System.out.println("Sign Up Button Verified");
    }

    //********************** TEST CASE 5 ************************//

    @Test(priority = 5)
    public void verifyRegisterNavigation() {

        driver.findElement(By.xpath("//a[contains(text(),'Sign Up')]")).click();

        String url = driver.getCurrentUrl();

        Assert.assertEquals(url,
                "https://www.v2.guvi.in/register/");

        System.out.println("Register Page Opened Successfully");
    }

    //********************** TEST CASE 6 ************************//

    @Test(priority = 6)
    public void validLogin() {

        driver.findElement(By.xpath("//a[contains(text(),'Login')]")).click();

        driver.findElement(By.id("email"))
                .sendKeys("kirthisivam2504@gmail.com");

        driver.findElement(By.id("password"))
                .sendKeys("KirthiAj@123");

        driver.findElement(By.id("login-btn")).click();

        Assert.assertTrue(driver.getCurrentUrl().contains("dashboard"));

        System.out.println("Valid Login Successful");
    }

    //********************** TEST CASE 7 ************************//

    @Test(priority = 7)
    public void invalidLogin() {

        driver.findElement(By.xpath("//a[contains(text(),'Login')]")).click();

        driver.findElement(By.id("email"))
                .sendKeys("kirthi@gmail.com");

        driver.findElement(By.id("password"))
                .sendKeys("123456");

        driver.findElement(By.id("login-btn")).click();

        String error = driver.findElement(By.className("invalid-feedback")).getText();

        System.out.println(error);

        Assert.assertTrue(error.contains("Invalid"));

        System.out.println("Invalid Login Verified");
    }

    //********************** TEST CASE 8 ************************//

    @Test(priority = 8)
    public void verifyMenuItems() {

        Assert.assertTrue(driver.findElement(By.linkText("Courses")).isDisplayed());

        Assert.assertTrue(driver.findElement(By.linkText("LIVE Classes")).isDisplayed());

        Assert.assertTrue(driver.findElement(By.linkText("Practice")).isDisplayed());

        System.out.println("Menu Items Verified");
    }

    //********************** TEST CASE 9 ************************//

    @Test(priority = 9)
    public void verifyDobbyAssistant() {

        // Update locator if required

        WebElement dobby = driver.findElement(By.tagName("iframe"));

        Assert.assertTrue(dobby.isDisplayed());

        System.out.println("Dobby Assistant Displayed");
    }

    //********************** TEST CASE 10 ************************//

    @Test(priority = 10)
    public void logoutTest() {

        // Login

        driver.findElement(By.xpath("//a[contains(text(),'Login')]")).click();

        driver.findElement(By.id("email"))
                .sendKeys("kirthisivam2504@gmail.com");

        driver.findElement(By.id("password"))
                .sendKeys("KirthiAj@123");

        driver.findElement(By.id("login-btn")).click();

        // Logout (Update locator if necessary)

        driver.findElement(By.id("profile")).click();

        driver.findElement(By.linkText("Logout")).click();

        Assert.assertTrue(driver.getCurrentUrl().contains("login"));

        System.out.println("Logout Successful");
    }

    //********************** TEARDOWN ************************//

    @AfterMethod
    public void tearDown() {

        if (driver != null) {
            driver.quit();
        }

        System.out.println("Browser Closed");
    }
}