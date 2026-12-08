import numpy as np
from fastembed import TextEmbedding

# Δοκιμαστικά δεδομένα, όχι επαληθευμένη νομοθεσία
documents = [
    "Η κανονική άδεια για τον πρώτο χρόνο εργασίας είναι 20 εργάσιμες ημέρες σε πενθήμερο.",
    "Οι υπερωρίες αμείβονται με προσαύξηση 40% στο ωρομίσθιο.",
    "Η εργασία την Κυριακή αμείβεται με προσαύξηση 75%.",
    "Σε περίπτωση απόλυσης ο εργοδότης πρέπει να καταβάλει αποζημίωση.",
    "Ο εργαζόμενος έχει δικαίωμα σε διάλειμμα τουλάχιστον 15 λεπτών όταν δουλεύει πάνω από 6 ώρες.",
]
question = "How many vacation days do I get in my first year of work?"

model = TextEmbedding("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")

doc_vectors = np.array(list(model.embed(documents)))
query_vector = np.array(list(model.embed([question])))[0]
print("shape:", doc_vectors.shape)
print("norms:", np.linalg.norm(doc_vectors, axis=1).round(3))

# Κανονικοποίηση: έτσι το dot product γίνεται cosine similarity
doc_vectors = doc_vectors / np.linalg.norm(doc_vectors, axis=1, keepdims=True)
query_vector = query_vector / np.linalg.norm(query_vector)

scores = doc_vectors @ query_vector
for score, doc in sorted(zip(scores, documents), reverse=True):
    print(f"{score:.3f}  {doc}")