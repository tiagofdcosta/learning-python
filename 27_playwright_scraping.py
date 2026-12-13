from playwright.sync_api import sync_playwright

url = 'https://tiagofdcosta.github.io'

with sync_playwright() as p:
  browser = p.chromium.launch(headless=False, slow_mo=2000)             # headless = False (Abri o navegador para visualizar acçoes)        slow_mo: para ver os passos mais lentamente
  page = browser.new_page()
  page.goto(url)

  page.get_by_text('Certifications', exact=True).click()

  certifications = page.locator('details').filter(
    has=page.get_by_text('Certifications', exact=True)
  )
  certification_links = certifications.locator('a')

  for index in range(certification_links.count()):
    certification = certification_links.nth(index)
    print(f"\nTiago Costa Certifications: {certification.inner_text()}: {certification.get_attribute('href')}")

  browser.close()
