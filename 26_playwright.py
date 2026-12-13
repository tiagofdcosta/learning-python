                    # PLAYWRIGHT
    # Extrair dados de um site. Testar paginas web
    # Utiliza navegador real e permite interagir com ele (simular inicios de sessao, captura de ecran....)
       
        # pip3 install pytest-playwright
        # playwright install                    Instalar funcionalidades


        # Abrir Navegador
from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:                                  # p = variavel
    browser = p.chromium.launch(headless=False, slow_mo=1000)               # headless=False : permite ver a pagina a abrir
    context = browser.new_context()                                         # Context é quando abre um novo separador
    page = browser.new_page()                                               # Quando tem so uma pagina
    page = context.new_page()                                               # Varias paginas/separadores


        
        # Navegar numa pagina
    page.goto("https://playwright.dev")                         # https = obrigatorio                   # goto: ir para um link    goback: ir para a pagina anterior      go.forward: ir para a pagina seguinte
    
        # Buscar info da pagina
    print(f"Titulo da Pagina: {page.title()}")                         # imprime o titulo da pagina

        # Selecionar elemento da Pagina
            # 1a Formula XPATH (NAO RECOMENDAVEL)
    page.locator("xpath= COLOCAR XPATH de determinado botao da pagina").click()                    # xpath : linguagem para localizar elementos por caminho
            
            # 2a Formula (GET_BY)
    # No terminal, digitar: playwright codegen (site)
    botton = page.get_by_role("link", name="Get started")
    with context.expect_page() as page2_info:                            # o click vai gerar esta nova pagina
        botton.click()

            # Ver os varios elementos
    links = page.get_by_role("link").all()
    for link in links:                              # ver todos os links da pagina
        print(link) 

            # Nova pagina em branco
    page2 = context.new_page()

            # Nova Pagina: Criar contextos e depois:
    page2 = page2_info.value
    page2.goto("SITE")


            # Preencher formularios
    page.get_by_role("textbox", name="nome").fill("Tiago")                  # exemplo (nao funciona)
    page.get_by_role("textbox", name="email").fill("tiago@gmail.com")
    page.get_by_role("botton", name="Entrar").click()                       # clicar no botao

            # Esperar elemento no ecran
    novo_botao = page.get_by_role("link", name="Entrar")                         # Tem um temporizador que espera, caso o botao nao apareça logo no ecran.
    expect(novo_botao).to_be_visible                                                    # necessario importar expect
    novo_botao.click() 

        # Fechar pagina
    browser.close()









# import re
# from playwright.sync_api import Page, expect

# def test_has_title(page: Page):
#     page.goto("https://playwright.dev/")

#     # Expect a title "to contain" a substring.
#     expect(page).to_have_title(re.compile("Playwright"))

# def test_get_started_link(page: Page):
#     page.goto("https://playwright.dev/")

#     # Click the get started link.
#     page.get_by_role("link", name="Get started").click()

#     # Expects page to have a heading with the name of Installation.
#     expect(page.get_by_role("heading", name="Installation")).to_be_visible()


# # PARA TESTAR, ESCREVER NO TERMINAL: 1. cd "/Users/tiagocosta/Python/Programs"      2. python3 -m pytest Learning/07_scaping/21_playwright.py    (pytest direcçao_do_ficheiro)
