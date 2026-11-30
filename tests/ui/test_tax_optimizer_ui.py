from playwright.sync_api import Page, expect
from pages.navbar_component import NavbarComponent
from pages.tax_optimizer_page import TaxOptimizerPage


def test_otimizador_fiscal_melhor_opcao_menor_ir(
    logged_page: Page,
    navbar: NavbarComponent,
    tax_optimizer_page: TaxOptimizerPage,
):
    """Valida a digitação do valor de resgate, submissão da análise fiscal e exibição da Melhor Opção."""
    navbar.navegar_para_otimizador_fiscal()
    tax_optimizer_page.simular_resgate("1000.00")

    expect(tax_optimizer_page.badge_melhor_opcao).to_be_visible(timeout=8000)
    expect(tax_optimizer_page.badge_melhor_opcao).to_contain_text("MELHOR OPÇÃO")
    expect(tax_optimizer_page.linha_melhor_opcao).to_contain_text("ISENTO")