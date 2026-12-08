# Generated from Selenium IDE
# Test name: t09 - run calc for field on save
import pytest
import time
import json
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

class Test_09_run_calc_for_field_on_save:
  def setup_method(self, method):
    self.driver = self.selectedBrowser
    self.vars = {}
  def teardown_method(self, method):
    self.driver.quit()

  def test_09_run_calc_for_field_on_save(self):
    self.driver.get("http://127.0.0.1/")
    self.driver.find_element(By.LINK_TEXT, "My Projects").click()
    self.driver.execute_script("if($('#table-proj_table').text().indexOf('Extra Calculation Functions Test')>-1) document.body.setAttribute('data-hasproj',1)")
    assert len(self.driver.find_elements(By.CSS_SELECTOR, "body[data-hasproj]")) > 0
    self.driver.find_element(By.LINK_TEXT, "Extra Calculation Functions Test").click()
    self.driver.find_element(By.CSS_SELECTOR, "a[href*=\"online_designer.php\"]").click()
    self.driver.find_element(By.LINK_TEXT, "Basic Demography Form").click()
    self.driver.find_element(By.ID, "btn-first_name-sh-f").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.visibility_of_element_located((By.ID, "field_type")))
    self.driver.find_element(By.ID, "field_type").find_element(By.CSS_SELECTOR, "*[value='text']").click()
    self.driver.find_element(By.ID, "field_name").send_keys("test_for_save")
    self.driver.execute_script("$('#field_annotation').val('@CALCTEXT(1)')")
    self.driver.find_element(By.CSS_SELECTOR, "button[style*=\"bold\"]").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.ID, "test_for_save-tr")))
    time.sleep(1)
    self.driver.find_element(By.LINK_TEXT, "Record Status Dashboard").click()
    self.driver.find_element(By.CSS_SELECTOR, "a[href*=\"DataEntry/index.php\"]:not([href*=\"id=&\"])").click()
    self.driver.find_element(By.ID, "submit-btn-saverecord").click()
    self.driver.find_element(By.CSS_SELECTOR, "a[href*=\"online_designer.php\"]").click()
    self.driver.find_element(By.LINK_TEXT, "Basic Demography Form").click()
    self.driver.find_element(By.CSS_SELECTOR, "#test_for_save-tr a[data-field-action=\"edit-field\"]").click()
    time.sleep(0.5)
    WebDriverWait(self.driver, 30).until(expected_conditions.visibility_of_element_located((By.ID, "field_name")))
    self.driver.execute_script("$('#field_annotation').val('@CALCTEXT(2)')")
    self.driver.find_element(By.CSS_SELECTOR, "button[style*=\"bold\"]").click()
    time.sleep(0.5)
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.ID, "test_for_save-tr")))
    self.driver.find_element(By.LINK_TEXT, "Record Status Dashboard").click()
    self.driver.find_element(By.XPATH, "//button[contains(.,'Add new record')]").click()
    self.vars["newRecord"] = self.driver.find_element(By.CSS_SELECTOR, "#record-home-link b").text
    self.driver.find_element(By.ID, "submit-btn-saverecord").click()
    self.driver.find_element(By.LINK_TEXT, "Record Status Dashboard").click()
    self.driver.find_element(By.CSS_SELECTOR, "a[href*=\"DataEntry/index.php\"]:not([href*=\"id=&\"])").click()
    assert self.driver.find_element(By.CSS_SELECTOR, "#record-home-link b").text != self.vars["newRecord"]
    assert len(self.driver.find_elements(By.CSS_SELECTOR, "[name=\"test_for_save\"][value=\"1\"]")) > 0
    self.driver.find_element(By.CSS_SELECTOR, "a[href*=\"ExternalModules/manager/project.php\"]").click()
    self.driver.find_element(By.CSS_SELECTOR, "tr[data-module=\"extra_calculation_functions\"] .external-modules-configure-button").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.NAME, "calc-values-on-save-enable")))
    None if (element := self.driver.find_element(By.NAME, "calc-values-on-save-enable")).is_selected() else element.click()
    self.driver.find_element(By.CSS_SELECTOR, "tr[field=\"calc-values-on-save-form\"] .select2").click()
    self.driver.find_element(By.CSS_SELECTOR, "li[id^=\"select2-calc-values-on-save-form\"]").click()
    self.driver.find_element(By.CSS_SELECTOR, "tr[field=\"calc-values-on-save-field\"] .select2").click()
    self.driver.find_element(By.CSS_SELECTOR, "li[id^=\"select2-calc-values-on-save-field\"][id$=\"test_for_save\"]").click()
    self.driver.find_element(By.CSS_SELECTOR, "#external-modules-configure-modal .modal-footer .save").click()
    time.sleep(2)
    self.driver.find_element(By.LINK_TEXT, "Record Status Dashboard").click()
    self.driver.find_element(By.CSS_SELECTOR, "a[href*=\"DataEntry/index.php\"][href*=\"id="+self.vars["newRecord"]+"\"]").click()
    assert self.driver.find_element(By.CSS_SELECTOR, "#record-home-link b").text == self.vars["newRecord"]
    self.driver.find_element(By.ID, "submit-btn-saverecord").click()
    self.driver.find_element(By.LINK_TEXT, "Record Status Dashboard").click()
    self.driver.find_element(By.CSS_SELECTOR, "a[href*=\"DataEntry/index.php\"]:not([href*=\"id=&\"])").click()
    assert self.driver.find_element(By.CSS_SELECTOR, "#record-home-link b").text != self.vars["newRecord"]
    assert len(self.driver.find_elements(By.CSS_SELECTOR, "[name=\"test_for_save\"][value=\"2\"]")) > 0
    self.driver.find_element(By.LINK_TEXT, "Record Status Dashboard").click()
    self.driver.find_element(By.CSS_SELECTOR, "a[href*=\"DataEntry/record_home.php\"][href*=\"id="+self.vars["newRecord"]+"\"]").click()
    assert self.driver.find_element(By.CSS_SELECTOR, "#record-home-link b").text == self.vars["newRecord"]
    self.driver.find_element(By.ID, "recordActionDropdownTrigger").click()
    self.driver.find_element(By.CSS_SELECTOR, "a[onclick*=\"delete_record_dialog\"]").click()
    self.driver.find_element(By.XPATH, "//div[@aria-describedby='delete_record_dialog']//button[contains(.,'DELETE')]").click()
    self.driver.find_element(By.XPATH, "//button[contains(.,'Close')]").click()
    time.sleep(2)
