
/* NoteHub - simple frontend logic.
   Notes are saved in the browser (localStorage).
*/

const $ = (s) => document.querySelector(s);

const ICONS = {
    'Computer Science': 'bi-cpu',
    'Mathematics': 'bi-calculator',
    'Management': 'bi-briefcase',
    'Electronics': 'bi-motherboard',
    'English': 'bi-book'
};


// ---------- HTML ESCAPE ----------

function esc(t) {

    return String(t).replace(/[&<>"]/g, c => ({
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;'
    }[c]));

}

// ---------- MOBILE SIDEBAR ----------

const menuBtn = $('#menuBtn');

if (menuBtn) {

    menuBtn.onclick = () => $('#sidebar').classList.toggle('open');

}

// ---------- EXPLORE NOTES PAGE ----------


if ($('#exploreGrid')) {

    const search = $('#search');
    const cat = $('#category');
    const grid = $('#exploreGrid');

    const show = () => {

        const notes = grid.querySelectorAll('.explore-note');

        let count = 0;

        notes.forEach(note => {

            const title = note.dataset.title;
            const subject = note.dataset.subject;

            const searchMatch = title.includes(
                search.value.toLowerCase().trim()
            );

            const categoryMatch =
                !cat.value || subject === cat.value;

            if (searchMatch && categoryMatch) {
                note.style.display = '';
                count++;
            } else {
                note.style.display = 'none';
            }

        });

        $('#count').textContent = count + ' notes found';

    };

    search.oninput = show;
    cat.onchange = show;

    show();

}


// ---------- UPLOAD NOTES PAGE ----------

if ($('#uploadForm')) {

    const file = $('#pdf');
    const msg = $('#fileName');

    $('#drop').onclick = () => file.click();

    file.onchange = () => {

        const f = file.files[0];

        if (f && !f.name.toLowerCase().endsWith('.pdf')) {

            msg.textContent = 'Please select a PDF file only.';

            file.value = '';

            return;
        }

        msg.textContent = f ? f.name : 'Click to choose a PDF file';

    };


   
$('#uploadForm').onsubmit = (e) => {

    const title = $('#title').value.trim();
    const subject = $('#subject').value;
    const desc = $('#desc').value.trim();
    const pdf = file.files[0];

    if (!title || !subject || !desc || !pdf) {
        e.preventDefault();
        $('#error').classList.remove('d-none');
        return;
    }

    if (!pdf.name.toLowerCase().endsWith('.pdf')) {
        e.preventDefault();
        msg.textContent = 'Please select a PDF file only.';
        return;
    }

};


}