import os
from typing import List, Optional

class EmbeddingService:
    async def get_embedding(text: str) -> List[float]:
        """Retorna o embedding do texto como lista de floats.

        Implementação carrega `sentence-transformers` sob demanda. Em runtime real,
        instale `sentence-transformers` e `torch`.
        """
        try:
            from sentence_transformers import SentenceTransformer
        except Exception as e:
            raise RuntimeError("sentence-transformers não está instalado. Instale com pip install sentence-transformers torch") from e

        if _model is None:
            _model = SentenceTransformer(os.getenv("SENTENCE_MODEL", "all-MiniLM-L6-v2"))

        emb = _model.encode(text)
        return [float(x) for x in emb.tolist()]
