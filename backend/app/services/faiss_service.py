import faiss
import numpy as np

index = faiss.IndexFlatL2(384)

def add_vector(embedding):
    
    vector = np.array([embedding]).astype('float32')
    
    index.add(vector)
    

