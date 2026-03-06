#!/usr/bin/env python3
"""SAP RFC Explorer — Catálogo e Simulador de BAPIs"""
import argparse
import json
import sys

from tabulate import tabulate

from src.catalog.catalog_data import BAPI_CATALOG, ENTITY_LABELS if False else (BAPI_CATALOG,)
from src.simulator.rfc_simulator import RFCSimulator


def list_bapis(module_filter: str | None = None) -> None:
    rows = []
    for name, defn in BAPI_CATALOG.items():
        if module_filter and defn.module.upper() != module_filter.upper():
            continue
        rows.append([
            defn.module,
            name,
            defn.description[:60],
            ", ".join(defn.tables_used[:3]),
        ])
    print(tabulate(rows, headers=["Módulo", "BAPI", "Descrição", "Tabelas SAP"], tablefmt="rounded_outline"))
    print(f"\nTotal: {len(rows)} BAPIs catalogadas")


def show_bapi(bapi_name: str) -> None:
    defn = BAPI_CATALOG.get(bapi_name.upper())
    if not defn:
        print(f"❌ BAPI '{bapi_name}' não encontrada. Use --list para ver as disponíveis.")
        sys.exit(1)

    print(f"\n{'='*60}")
    print(f"📦 {defn.name} [{defn.module}]")
    print(f"{'='*60}")
    print(f"Descrição: {defn.description}")
    print(f"Tabelas:   {', '.join(defn.tables_used)}")
    if defn.notes:
        print(f"⚠️  Notas:   {defn.notes}")

    print("\n📋 Parâmetros:")
    rows = [
        [p.name, p.direction, p.type, "✓" if not p.optional else "", p.description]
        for p in defn.params
    ]
    print(tabulate(rows, headers=["Parâmetro", "Direção", "Tipo", "Obrig.", "Descrição"], tablefmt="simple"))

    print("\n🐍 Exemplo Python:")
    example_params = {p.name: p.example for p in defn.params if p.direction == "IN" and p.example}
    print(f"""
from src.simulator.rfc_simulator import RFCSimulator

sim = RFCSimulator()
result = sim.call(
    "{defn.name}",
    {',\\n    '.join(f'{k}="{v}"' for k, v in example_params.items())}
)
print(result)
""")


def simulate_bapi(bapi_name: str) -> None:
    defn = BAPI_CATALOG.get(bapi_name.upper())
    if not defn:
        print(f"❌ BAPI '{bapi_name}' não encontrada.")
        sys.exit(1)

    sim = RFCSimulator()
    result = sim.call(bapi_name.upper())
    print(f"\n🔄 Simulando {bapi_name}...")
    print(json.dumps(result, indent=2, default=str, ensure_ascii=False))


def export_catalog(output_file: str) -> None:
    catalog = {
        name: {
            "module": defn.module,
            "description": defn.description,
            "tables_used": defn.tables_used,
            "notes": defn.notes,
            "params": [
                {
                    "name": p.name,
                    "type": p.type,
                    "direction": p.direction,
                    "optional": p.optional,
                    "description": p.description,
                    "example": p.example,
                }
                for p in defn.params
            ],
        }
        for name, defn in BAPI_CATALOG.items()
    }
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=2, ensure_ascii=False)
    print(f"✅ Catálogo exportado: {output_file} ({len(catalog)} BAPIs)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="SAP RFC Explorer — Catálogo e Simulador")
    parser.add_argument("--list", action="store_true", help="Lista todas as BAPIs catalogadas")
    parser.add_argument("--module", help="Filtra por módulo (MM/SD/FI/HR)")
    parser.add_argument("--bapi", help="Mostra detalhes de uma BAPI específica")
    parser.add_argument("--simulate", help="Simula execução de uma BAPI")
    parser.add_argument("--export", metavar="FILE", help="Exporta catálogo completo como JSON")
    args = parser.parse_args()

    if args.export:
        export_catalog(args.export)
    elif args.simulate:
        simulate_bapi(args.simulate)
    elif args.bapi:
        show_bapi(args.bapi)
    elif args.list:
        list_bapis(args.module)
    else:
        parser.print_help()
