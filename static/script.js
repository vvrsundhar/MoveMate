const uploadBox = document.querySelector(".upload-box");
const fileInput = document.getElementById("fileInput");

const heading = uploadBox.querySelector("h2");
const info = uploadBox.querySelector("p");

const uploadBtn = document.getElementById("uploadBtn");
const cancelBtn = document.getElementById("cancelBtn");

const selectedFiles = document.getElementById("selectedFiles");

const uploadHint = document.getElementById("uploadHint");

fileInput.addEventListener("change", updateFile);

function updateFile(){

    if(fileInput.files.length === 0) return;

    const files = fileInput.files;

    heading.textContent = files.length + (files.length === 1 ? " file selected" : " files selected");

    let totalSize = 0;

    let html = "";

    for(let i = 0; i < files.length; i++){

        const file = files[i];

        totalSize += file.size;

        const url = URL.createObjectURL(file);

        html += `
            <a href="${url}"
               target="_blank"
               class="selected-file-link">
                ${file.name}
            </a>
        `;

        if(i < files.length - 1){

            html += ", ";

        }

    }

    info.textContent =
        "Total Size: " +
        (totalSize/(1024*1024)).toFixed(2) +
        " MB";

    selectedFiles.innerHTML = html;

    uploadBtn.disabled = false;

    cancelBtn.style.display = "inline-block";

    uploadHint.style.display = "none";

}

cancelBtn.addEventListener("click", function(){

    fileInput.value = "";

    heading.textContent = "Choose a file or Drag & Drop";

    info.textContent = "Supports all file types";

    selectedFiles.innerHTML = "";

    uploadBtn.disabled = true;

    cancelBtn.style.display = "none";

    uploadHint.style.display = "block";

});

uploadBox.addEventListener("dragover",function(e){

    e.preventDefault();

    uploadBox.classList.add("dragover");

});

uploadBox.addEventListener("dragleave",function(){

    uploadBox.classList.remove("dragover");

});

uploadBox.addEventListener("drop",function(e){

    e.preventDefault();

    uploadBox.classList.remove("dragover");

    fileInput.files=e.dataTransfer.files;

    updateFile();

});