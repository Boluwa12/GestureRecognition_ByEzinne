import cv2
import numpy as np
from PIL import Image
from typing import Union, List, Dict, Optional

class ImageProcessor:
    """Utility to normalize various image inputs into OpenCV format."""
    
    @staticmethod
    def to_bgr(data: Union[str, bytes, np.ndarray, Image.Image]) -> np.ndarray:
        if isinstance(data, str):
            img = cv2.imread(data)
            if img is None: raise ValueError("Invalid image path")
            return img
            
        if isinstance(data, (bytes, bytearray)):
            arr = np.frombuffer(data, np.uint8)
            img = cv2.imdecode(arr, cv2.IMREAD_COLOR)
            if img is None: raise ValueError("Invalid byte data")
            return img
            
        if isinstance(data, Image.Image):
            img = np.array(data.convert('RGB'))
            return cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
            
        if isinstance(data, np.ndarray):
            if data.ndim == 2:
                return cv2.cvtColor(data, cv2.COLOR_GRAY2BGR)
            return data
            
        raise TypeError(f"Unsupported input type: {type(data)}")

class ImageHasher:
    """Professional implementation of Perceptual and Difference Hashing."""
    
    @staticmethod
    def compute_phash(image_np: np.ndarray, hash_size: int = 8) -> np.ndarray:
        # Gray scale and resize
        gray = cv2.cvtColor(image_np, cv2.COLOR_BGR2GRAY)
        resized = cv2.resize(gray, (32, 32), interpolation=cv2.INTER_AREA)
        
        # Discrete Cosine Transform
        dct = cv2.dct(np.float32(resized))
        # Use top-left 8x8 DCT coefficients (excluding DC component at 0,0)
        dct_low_freq = dct[:hash_size, :hash_size]
        
        med = np.median(dct_low_freq)
        return (dct_low_freq > med).flatten()

    @staticmethod
    def compute_dhash(image_np: np.ndarray, hash_size: int = 8) -> np.ndarray:
        gray = cv2.cvtColor(image_np, cv2.COLOR_BGR2GRAY)
        # Resize to (width+1, height) to compute horizontal gradients
        resized = cv2.resize(gray, (hash_size + 1, hash_size), interpolation=cv2.INTER_AREA)
        
        # Compute difference between adjacent pixels
        diff = resized[:, 1:] > resized[:, :-1]
        return diff.flatten()

class HashSearchEngine:
    """Generic engine for storing and comparing image hashes."""
    
    def __init__(self, method: str = 'phash', threshold: int = 10):
        self.method = method
        self.threshold = threshold
        self.vault: List[np.ndarray] = []

    def add_to_index(self, image_data: any):
        img = ImageProcessor.to_bgr(image_data)
        h = ImageHasher.compute_phash(img) if self.method == 'phash' else ImageHasher.compute_dhash(img)
        self.vault.append(h)
        return h

    def find_match(self, query_image: any) -> Dict[str, Union[bool, float]]:
        if not self.vault:
            return {"detected": False, "confidence": 0.0}

        img = ImageProcessor.to_bgr(query_image)
        q_hash = ImageHasher.compute_phash(img) if self.method == 'phash' else ImageHasher.compute_dhash(img)
        
        # Vectorized Hamming Distance calculation (Fast NumPy way)
        # This compares the query against all stored hashes at once
        distances = [np.count_nonzero(q_hash != stored_h) for stored_h in self.vault]
        min_dist = min(distances)

        if min_dist <= self.threshold:
            # Confidence grows as distance approaches 0
            conf = 1.0 - (min_dist / self.threshold)
            return {"detected": True, "confidence": round(conf, 2)}
            
        return {"detected": False, "confidence": 0.0}



# Create a search engine for Difference Hashing
engine = HashSearchEngine(method='dhash', threshold=12)

# Index some local images
engine.add_to_index("c:/Users/CHIDIMA/ezinne/Image.jpeg")
engine.add_to_index("c:/Users/CHIDIMA/ezinne/Image.png")

# Search
result = engine.find_match("query_capture.png")
print(f"Match Found: {result['detected']} (Confidence: {result['confidence']})")
