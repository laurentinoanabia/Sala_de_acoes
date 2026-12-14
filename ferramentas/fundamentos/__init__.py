"""Base fundamentalista do Setor Básico (dados abertos da CVM + mercado).

Módulos:
  coletar     baixa os arquivos oficiais da CVM e guarda só as linhas das empresas do setor
  mercado     baixa cotações (fonte complementar, nunca rotulada como CVM)
  padronizar  transforma as contas da CVM em linhas padronizadas (com conta de origem)
  calcular    calcula indicadores com fórmula, insumos e observações
  exportar    gera JSON para o site e planilhas Excel
"""
