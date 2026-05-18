import os
import uuid

from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from flask_login import login_required, current_user
from PIL import Image

from app.models import db, Photo, UserRole

photos_bp = Blueprint("photos", __name__)


MAX_IMAGE_SIZE = 4000


@photos_bp.route("/upload", methods=["GET", "POST"])
@login_required
def upload():

    if request.method == "POST":

        # limit dla zwykłego usera
        if current_user.role == UserRole.USER:

            photo_count = Photo.query.filter_by(user_id=current_user.id).count()

            if photo_count >= 5:
                flash("Osiągnięto limit 5 zdjęć")
                return redirect(url_for("photos.upload"))

        file = request.files.get("photo")

        if not file:
            flash("Brak pliku")
            return redirect(url_for("photos.upload"))

        try:
            image = Image.open(file)

            width, height = image.size

            # ochrona Pixel Flood
            if width > MAX_IMAGE_SIZE or height > MAX_IMAGE_SIZE:
                flash("Obraz ma zbyt dużą rozdzielczość")
                return redirect(url_for("photos.upload"))

        except Exception:
            flash("Nieprawidłowy obraz")
            return redirect(url_for("photos.upload"))

        # UUID → ochrona przed Path Traversal
        if "." not in file.filename:
            flash("Nieprawidłowy plik")
            return redirect(url_for("photos.upload"))

        extension = file.filename.rsplit(".", 1)[-1].lower()

        filename = f"{uuid.uuid4()}.{extension}"

        path = os.path.join(
            current_app.config["UPLOAD_FOLDER"],
            filename
        )

        file.seek(0)

        file.save(path)

        photo = Photo(
            filename=filename,
            original_filename=file.filename,
            user_id=current_user.id
        )

        db.session.add(photo)
        db.session.commit()

        flash("Zdjęcie dodane")

        return redirect(url_for("photos.gallery"))

    return render_template("upload.html")


@photos_bp.route("/gallery")
def gallery():

    photos = Photo.query.all()

    return render_template("gallery.html", photos=photos)