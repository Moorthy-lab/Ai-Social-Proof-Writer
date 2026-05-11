import os
import shutil
from fastapi import FastAPI, UploadFile, File, Form
from testimonial_service import generate_testimonial

app = FastAPI(title="AI Social Proof Writer")

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/generate")
async def generate(
    brand: str = Form(...),
    product: str = Form(...),
    review: str = Form(...),
    image: UploadFile = File(...)
):
    image_path = os.path.join(UPLOAD_DIR, image.filename)

    with open(image_path, "wb") as buffer:
        shutil.copyfileobj(image.file, buffer)

    return generate_testimonial(
        brand=brand,
        product=product,
        review=review,
        image_name=image.filename
    )
