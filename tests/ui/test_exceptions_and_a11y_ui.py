from playwright.sync_api import Page, expect
from pages.navbar_component import NavbarComponent
from pages.portfolio_page import PortfolioPage

def test_submissao_formulario_vazio_carteira(page: Page):
    page.goto("http://localhost:3000")  # Substitui pelo URL correto da aplicação
    navbar = NavbarComponent(page)
    portfolio_page = PortfolioPage(page)
    navbar.navegar_para_carteira()
    portfolio_page.botao_adicionar.click()
    expect(portfolio_page.alerta_erro).to_be_visible(timeout=5000)

def test_tentativa_insercao_aporte_negativo(page: Page):
    page.goto("http://localhost:3000")
    navbar = NavbarComponent(page)
    portfolio_page = PortfolioPage(page)
    navbar.navegar_para_carteira()
    portfolio_page.cadastrar_aporte(
        ativo="Poupança",
        quantidade="-500.00",
        preco="-1.50",
        dias_inv="30",
        dias_plan="180"
    )
    expect(portfolio_page.alerta_erro).to_be_visible(timeout=5000)

def test_acessibilidade_elementos_interativos(page: Page):
    page.goto("http://localhost:3000")
    navbar = NavbarComponent(page)
    navbar.navegar_para_carteira()
    expect(navbar.link_carteira).to_be_visible()