"""RFC Simulator — Simula respostas de BAPIs SAP"""
from __future__ import annotations

import json
import random
from datetime import date, timedelta
from typing import Any

from src.catalog.catalog_data import BAPI_CATALOG, BAPIDefinition


class RFCSimulator:
    """Simula execução de BAPIs SAP sem conexão real."""

    def call(self, bapi_name: str, **kwargs) -> dict[str, Any]:
        defn: BAPIDefinition | None = BAPI_CATALOG.get(bapi_name)
        if not defn:
            return {"RETURN": [{"TYPE": "E", "MESSAGE": f"BAPI '{bapi_name}' não encontrada no catálogo"}]}

        # Gera resposta simulada baseada na definição
        result: dict[str, Any] = {}
        for param in defn.params:
            if param.direction == "TABLE":
                result[param.name] = self._generate_table(param.name, defn.module)
            elif param.direction == "OUT":
                result[param.name] = {"STATUS": "OK", "MESSAGE": "Simulado com sucesso"}

        result["RETURN"] = [{"TYPE": "S", "MESSAGE": f"BAPI {bapi_name} executada em modo simulado"}]
        return result

    def _generate_table(self, table_name: str, module: str) -> list[dict]:
        generators = {
            "MARADETAIL": self._gen_materials,
            "STOCK_DETAIL": self._gen_stock,
            "PO_ITEMS": self._gen_po_items,
            "ORDER_ITEMS": self._gen_sales_orders,
            "BILLING_DOCS": self._gen_billing,
            "FI_DOCS": self._gen_fi_docs,
            "EMPLOYEE_DATA": self._gen_employees,
        }
        gen = generators.get(table_name)
        return gen() if gen else [{"SIMULATED": True}]

    def _gen_materials(self) -> list[dict]:
        return [
            {
                "MATNR": f"MAT{i:06d}",
                "MAKTX": f"Material Teste {i}",
                "MEINS": random.choice(["UN", "KG", "L"]),
                "MTART": random.choice(["FERT", "ROH", "HALB"]),
                "NETPR": round(random.uniform(10, 2000), 2),
            }
            for i in range(1, 6)
        ]

    def _gen_stock(self) -> list[dict]:
        return [{"MATNR": f"MAT{i:06d}", "WERKS": "1000", "LABST": round(random.uniform(0, 500), 2)} for i in range(1, 4)]

    def _gen_po_items(self) -> list[dict]:
        return [{"EBELN": f"45{i:08d}", "EBELP": "00010", "MATNR": f"MAT{i:06d}", "MENGE": round(random.uniform(10, 200), 2)} for i in range(1, 4)]

    def _gen_sales_orders(self) -> list[dict]:
        return [{"VBELN": f"00{i:08d}", "KUNNR": f"CLI{i:05d}", "NETWR": round(random.uniform(500, 50000), 2)} for i in range(1, 4)]

    def _gen_billing(self) -> list[dict]:
        return [{"VBELN": f"90{i:08d}", "NETWR": round(random.uniform(1000, 100000), 2)} for i in range(1, 4)]

    def _gen_fi_docs(self) -> list[dict]:
        return [{"BELNR": f"19{i:08d}", "BLART": "RV", "DMBTR": round(random.uniform(100, 50000), 2)} for i in range(1, 4)]

    def _gen_employees(self) -> list[dict]:
        return [{"PERNR": f"0000{i:04d}", "ENAME": f"Colaborador {i}", "PLANS": f"500{i:03d}"} for i in range(1, 4)]
