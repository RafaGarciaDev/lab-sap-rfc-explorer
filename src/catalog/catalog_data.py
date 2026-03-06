"""
Catálogo de BAPIs SAP — MM, SD, FI, HR
Documentação de parâmetros de entrada/saída e exemplos de uso.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class BAPIParam:
    name: str
    type: str
    direction: str  # "IN" | "OUT" | "TABLE"
    optional: bool = True
    description: str = ""
    example: Any = None


@dataclass
class BAPIDefinition:
    name: str
    module: str
    description: str
    params: list[BAPIParam] = field(default_factory=list)
    notes: str = ""
    tables_used: list[str] = field(default_factory=list)


BAPI_CATALOG: dict[str, BAPIDefinition] = {

    # ── MM — Materials Management ─────────────────────────────
    "BAPI_MATERIAL_GETALL": BAPIDefinition(
        name="BAPI_MATERIAL_GETALL",
        module="MM",
        description="Retorna lista completa de materiais com dados do mestre (MARA/MAKT)",
        tables_used=["MARA", "MAKT", "MARC", "MARD"],
        params=[
            BAPIParam("MATERIAL",    "MATNR",      "IN",    optional=True,  description="Número do material (filtro)", example="MAT000001"),
            BAPIParam("PLANT",       "WERKS_D",    "IN",    optional=True,  description="Planta (filtro)", example="1000"),
            BAPIParam("MARADETAIL",  "TABLE",      "TABLE", optional=False, description="Tabela resultado com dados MARA"),
            BAPIParam("RETURN",      "BAPIRETURN", "TABLE", optional=False, description="Mensagens de retorno"),
        ],
        notes="Sem filtros retorna TODOS os materiais. Use filtros em produção para evitar timeout.",
    ),

    "BAPI_MATERIAL_STOCK_REQ_LIST": BAPIDefinition(
        name="BAPI_MATERIAL_STOCK_REQ_LIST",
        module="MM",
        description="Consulta posição de estoque por material e planta (MARD)",
        tables_used=["MARD", "MARA"],
        params=[
            BAPIParam("MATERIAL",         "MATNR",      "IN",    optional=False, description="Número do material", example="MAT000001"),
            BAPIParam("PLANT",            "WERKS_D",    "IN",    optional=False, description="Planta", example="1000"),
            BAPIParam("STORAGE_LOCATION", "LGORT",      "IN",    optional=True,  description="Depósito", example="0001"),
            BAPIParam("STOCK_DETAIL",     "TABLE",      "TABLE", optional=False, description="Posição de estoque detalhada"),
            BAPIParam("RETURN",           "BAPIRETURN", "TABLE", optional=False, description="Mensagens de retorno"),
        ],
    ),

    "BAPI_PO_GETDETAIL": BAPIDefinition(
        name="BAPI_PO_GETDETAIL",
        module="MM",
        description="Retorna detalhes de pedidos de compra (EKKO/EKPO)",
        tables_used=["EKKO", "EKPO", "EKET"],
        params=[
            BAPIParam("PURCHASEORDER",  "EBELN",      "IN",    optional=False, description="Número do pedido de compra", example="4500000001"),
            BAPIParam("PO_HEADER",      "STRUCT",     "OUT",   optional=False, description="Cabeçalho do pedido"),
            BAPIParam("PO_ITEMS",       "TABLE",      "TABLE", optional=False, description="Itens do pedido"),
            BAPIParam("PO_SCHEDULE",    "TABLE",      "TABLE", optional=True,  description="Programação de entregas"),
            BAPIParam("RETURN",         "BAPIRETURN", "TABLE", optional=False, description="Mensagens de retorno"),
        ],
    ),

    # ── SD — Sales & Distribution ─────────────────────────────
    "BAPI_SALESORDER_GETLIST": BAPIDefinition(
        name="BAPI_SALESORDER_GETLIST",
        module="SD",
        description="Lista pedidos de venda com filtros por cliente, data e status",
        tables_used=["VBAK", "VBAP"],
        params=[
            BAPIParam("CUSTOMER_NUMBER", "KUNNR",     "IN",    optional=True,  description="Número do cliente", example="CLI00001"),
            BAPIParam("SALES_ORG",       "VKORG",     "IN",    optional=True,  description="Organização de vendas", example="1000"),
            BAPIParam("DOCUMENT_DATE",   "STRUCT",    "IN",    optional=True,  description="Intervalo de datas (SIGN/OPTION/LOW/HIGH)"),
            BAPIParam("ORDER_ITEMS",     "TABLE",     "TABLE", optional=False, description="Itens dos pedidos de venda"),
            BAPIParam("RETURN",          "BAPIRETURN","TABLE", optional=False, description="Mensagens de retorno"),
        ],
    ),

    "BAPI_BILLINGDOC_GETDETAIL": BAPIDefinition(
        name="BAPI_BILLINGDOC_GETDETAIL",
        module="SD",
        description="Detalhes de documentos de faturamento / notas fiscais de saída",
        tables_used=["VBRK", "VBRP"],
        params=[
            BAPIParam("BILLINGDOCUMENT", "VBELN",     "IN",    optional=False, description="Número da nota fiscal", example="9000000001"),
            BAPIParam("BILLING_DOCS",    "TABLE",     "TABLE", optional=False, description="Documentos de faturamento"),
            BAPIParam("RETURN",          "BAPIRETURN","TABLE", optional=False, description="Mensagens de retorno"),
        ],
    ),

    # ── FI — Financial Accounting ─────────────────────────────
    "BAPI_ACC_DOCUMENT_FIND": BAPIDefinition(
        name="BAPI_ACC_DOCUMENT_FIND",
        module="FI",
        description="Busca documentos contábeis no SAP FI (BKPF/BSEG)",
        tables_used=["BKPF", "BSEG", "SKA1"],
        params=[
            BAPIParam("COMP_CODE",   "BUKRS",      "IN",    optional=False, description="Empresa (Bukrs)", example="1000"),
            BAPIParam("FISC_YEAR",   "GJAHR",      "IN",    optional=True,  description="Exercício fiscal", example="2024"),
            BAPIParam("PSTNG_DATE",  "STRUCT",     "IN",    optional=True,  description="Intervalo de datas de lançamento"),
            BAPIParam("FI_DOCS",     "TABLE",      "TABLE", optional=False, description="Documentos FI encontrados"),
            BAPIParam("RETURN",      "BAPIRETURN", "TABLE", optional=False, description="Mensagens de retorno"),
        ],
    ),

    # ── HR — Human Resources ──────────────────────────────────
    "BAPI_EMPLOYEE_GETDATA": BAPIDefinition(
        name="BAPI_EMPLOYEE_GETDATA",
        module="HR",
        description="Retorna dados cadastrais de colaboradores",
        tables_used=["PA0001", "PA0002", "PA0006"],
        params=[
            BAPIParam("EMPLOYEE_ID",    "PERNR",     "IN",    optional=True,  description="Matrícula do funcionário", example="00001234"),
            BAPIParam("COMP_CODE",      "BUKRS",     "IN",    optional=True,  description="Empresa", example="1000"),
            BAPIParam("EMPLOYEE_DATA",  "TABLE",     "TABLE", optional=False, description="Dados dos colaboradores"),
            BAPIParam("RETURN",         "BAPIRETURN","TABLE", optional=False, description="Mensagens de retorno"),
        ],
    ),
}
