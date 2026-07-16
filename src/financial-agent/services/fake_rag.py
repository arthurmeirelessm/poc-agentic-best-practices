from __future__ import annotations


class FakeRAG:
    def __init__(self) -> None:
        self._documents = [
            {
                "id": "doc-001",
                "title": "Tesouro IPCA+",
                "content": (
                    "Título público cuja rentabilidade combina uma taxa fixa "
                    "com a variação do IPCA. A venda antes do vencimento está "
                    "sujeita à marcação a mercado."
                ),
                "tags": ["tesouro", "ipca", "renda fixa"],
            },
            {
                "id": "doc-002",
                "title": "CDI e CDB",
                "content": (
                    "O CDI é uma referência comum para investimentos de renda "
                    "fixa. CDBs podem pagar um percentual do CDI e podem contar "
                    "com cobertura do FGC dentro das regras aplicáveis."
                ),
                "tags": ["cdi", "cdb", "renda fixa"],
            },
            {
                "id": "doc-003",
                "title": "Diversificação",
                "content": (
                    "Diversificação distribui exposição entre classes, setores "
                    "e emissores. Ela reduz riscos específicos, mas não elimina "
                    "a possibilidade de perdas."
                ),
                "tags": ["carteira", "risco", "diversificação"],
            },
            {
                "id": "doc-004",
                "title": "Análise de ações",
                "content": (
                    "Uma análise de ações pode considerar fundamentos, preço, "
                    "endividamento, geração de caixa, setor, riscos e horizonte "
                    "do investidor."
                ),
                "tags": ["ações", "investimento", "análise"],
            },
        ]

    def search(self, query: str, limit: int = 3) -> list[dict]:
        terms = {
            term.casefold().strip(".,!?")
            for term in query.split()
            if len(term) >= 3
        }

        ranked = []
        for document in self._documents:
            searchable = (
                document["title"]
                + " "
                + document["content"]
                + " "
                + " ".join(document["tags"])
            ).casefold()

            score = sum(term in searchable for term in terms)
            ranked.append((score, document))

        ranked.sort(key=lambda item: item[0], reverse=True)

        selected = [
            document
            for score, document in ranked
            if score > 0
        ][:limit]

        if not selected:
            selected = [document for _, document in ranked[:limit]]

        return selected


fake_rag = FakeRAG()
