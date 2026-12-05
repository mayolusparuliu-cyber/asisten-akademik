"""Mesin chatbot akademik: intent recognition berbasis pencocokan aturan/kata kunci."""
import json
import re
import unicodedata
from pathlib import Path

def normalize(text: str) -> str:
    text = unicodedata.normalize("NFKD", str(text).lower())
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    return re.sub(r"\s+", " ", text).strip()

class AcademicChatbot:
    def __init__(self, knowledge_path=None):
        path = Path(knowledge_path) if knowledge_path else Path(__file__).with_name("knowledge_base.json")
        self.knowledge = json.loads(path.read_text(encoding="utf-8"))
        self.threshold = 1

    def recognize(self, message: str):
        normalized = normalize(message)
        if not normalized:
            return {"intent": None, "score": 0, "matched": [], "normalized": normalized, "fallback": True}
        scores = {}
        matches = {}
        for intent, item in self.knowledge.items():
            found = []
            for keyword in item["keywords"]:
                key = normalize(keyword)
                # Frasa utuh mengurangi salah cocok pada potongan kata.
                if key and re.search(r"(?<!\w)" + re.escape(key) + r"(?!\w)", normalized):
                    found.append(keyword)
            scores[intent] = len(found)
            matches[intent] = found
        best = max(scores, key=scores.get)
        score = scores[best]
        if score < self.threshold:
            return {"intent": None, "score": score, "matched": [], "normalized": normalized, "fallback": True}
        # Jika skor seri, sistem menolak tebakan agar tidak memberi jawaban yang keliru.
        winners = [key for key, value in scores.items() if value == score]
        if len(winners) > 1:
            return {"intent": None, "score": score, "matched": [], "normalized": normalized,
                    "fallback": True, "ambiguous": winners}
        return {"intent": best, "score": score, "matched": matches[best],
                "normalized": normalized, "fallback": False}

    def respond(self, message: str):
        result = self.recognize(message)
        if result["fallback"]:
            if not message.strip():
                answer = "Silakan tuliskan pertanyaan terlebih dahulu, misalnya: bagaimana cara mengisi KRS?"
            elif result.get("ambiguous"):
                labels = [self.knowledge[x]["label"] for x in result["ambiguous"]]
                answer = "Pertanyaan Anda mengarah ke lebih dari satu topik (" + " dan ".join(labels) + "). Bisa diperjelas?"
            else:
                answer = "Maaf, saya belum memahami pertanyaan tersebut. Coba gunakan topik seperti jadwal kuliah, tugas, UTS, UAS, dosen, nilai, KRS, KHS, pembayaran, atau kalender akademik."
        else:
            answer = self.knowledge[result["intent"]]["answer"]
        result["answer"] = answer
        return result
