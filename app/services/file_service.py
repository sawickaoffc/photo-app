import os
import uuid
from PIL import Image

from werkzeug.utils import secure_filename

UPLOAD_FOLDER = "uploads"
MAX_RESOLUTION = 4000


def generate_safe_filename(original_name):
    ext = original_name.rsplit(".", 1)[-1]
    return f"{uuid.uuid4()}.{ext}"


def save_file(file):
    filename = generate_safe_filename(file.filename)
    path = os.path.join(UPLOAD_FOLDER, filename)
    file.save(path)
    return filename


def validate_image(file):
    image = Image.open(file)
    width, height = image.size

    if width > 4000 or height > 4000:
        raise ValueError("Image too large")