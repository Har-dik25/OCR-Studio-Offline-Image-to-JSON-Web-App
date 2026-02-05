const input = document.getElementById("imageInput");
const preview = document.getElementById("preview");
const loader = document.getElementById("loader");
const form = document.getElementById("uploadForm");

input.onchange = () => {
    const file = input.files[0];
    if (file) {
        preview.src = URL.createObjectURL(file);
        preview.style.display = "block";
    }
};

form.onsubmit = () => {
    loader.style.display = "block";
};
