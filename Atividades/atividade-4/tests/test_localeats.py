from playwright.sync_api import Page, expect


# Responsável: Daniel Luis Bortolin da Silva
def test_abre_formulario_de_cadastro(page: Page):
    page.goto("https://local-eats-unisenac.vercel.app/", wait_until="domcontentloaded")
    page.wait_for_url("**/login.html", wait_until="domcontentloaded")

    login = page.locator("#loginForm")
    cadastro = page.locator("#registerForm")
    expect(login).to_be_visible()

    page.get_by_role("button", name="Criar Conta", exact=True).click()

    expect(cadastro.get_by_placeholder("Seu nome", exact=True)).to_be_visible()
    expect(cadastro.get_by_role("button", name="Registrar", exact=True)).to_be_visible()
    expect(login).to_be_hidden()
