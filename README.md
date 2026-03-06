# 🔬 Lab: SAP RFC Explorer

> Catálogo documentado de **BAPIs e RFCs SAP** com simulador de execução e exportação JSON. Base de referência para qualquer integração Python ↔ SAP.

---

## 📋 Sobre

Cataloga BAPIs dos módulos **MM, SD, FI e HR** com:
- Parâmetros de entrada/saída documentados
- Exemplos de chamada em Python
- Simulador de execução (sem SAP real)
- Exportação do catálogo como JSON

## 🚀 Uso

```bash
pip install -r requirements.txt

# Listar todas as BAPIs catalogadas
python main.py --list

# Simular execução de uma BAPI
python main.py --bapi BAPI_MATERIAL_GETALL

# Exportar catálogo como JSON
python main.py --export catalog_export.json
```

## 📄 Licença

MIT — Rafael Garcia
