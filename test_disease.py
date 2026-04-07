import io
from PIL import Image
from services.disease import predict_disease

# create a dummy plant image
img = Image.new('RGB', (100, 100), color = 'green')
print("Starting prediction...")
try:
    res = predict_disease(img)
    print("Result:", res)
except Exception as e:
    print("Failed!", e)
