from playwright.sync_api import Locator, Page
from pages.base_page import BasePage


class TaxOptimizerPage(BasePage):
    """Representa a aba do Otimizador Fiscal de Resgate (TaxSimulator.jsx - US04)."""

    def __init__(self, page: Page):
        super().__init__(page)
        self.campo_valor_resgate: Locator = page.locator(
            "input[type='number']"
        ).first
        self.botao_calcular: Locator = page.locator(
            "button:has-text('Simular Otimização')"
        ).first
        self.linha_melhor_opcao: Locator = page.locator(
            "table tbody tr:has-text('MELHOR OPÇÃO')"
        ).first
        self.badge_melhor_opcao: Locator = page.locator(
            "table tbody tr td:has-text('MELHOR OPÇÃO')"
        ).first

    def informar_valor_resgate(self, valor: str):
        self.campo_valor_resgate.wait_for(state="visible")
        self.campo_valor_resgate.fill(valor)

    def submeter_analise_fiscal(self):
        self.botao_calcular.click()

    def simular_resgate(self, valor: str):
        self.informar_valor_resgate(valor)
        self.submeter_analise_fiscal()