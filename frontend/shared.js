const SUPABASE_URL = "https://terluwyswyeinlcscule.supabase.co";
const SUPABASE_ANON_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InRlcmx1d3lzd3llaW5sY3NjdWxlIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzgwNzU1NTQsImV4cCI6MjA5MzY1MTU1NH0.V32VCBUj6ET5vhDo3Ezm8NmiLIKFGo3WtkVeOohGg6w";

const db = window.supabase.createClient(SUPABASE_URL, SUPABASE_ANON_KEY);

function showStatus(el, kind, message) {
    el.className = "status " + kind;
    el.textContent = message;
}

function clearStatus(el) {
    el.className = "status";
    el.textContent = "";
}

function formToObject(form) {
    const data = {};
    const formData = new FormData(form);
    for (const [key, value] of formData.entries()) {
        const trimmed = typeof value === "string" ? value.trim() : value;
        data[key] = trimmed === "" ? null : trimmed;
    }
    return data;
}

async function submitForm(form, table, statusEl, submitBtn) {
    clearStatus(statusEl);
    submitBtn.disabled = true;
    const originalLabel = submitBtn.textContent;
    submitBtn.textContent = "Submitting...";

    const data = formToObject(form);

    try {
        const { error } = await db.from(table).insert(data);
        if (error) {
            console.error("Supabase insert error:", error);
            showStatus(statusEl, "error", "Submission failed: " + error.message);
            return;
        }
        showStatus(statusEl, "success", "Thanks — we got your submission.");
        form.reset();
    } catch (err) {
        console.error("Unexpected error:", err);
        showStatus(statusEl, "error", "Something went wrong. Please try again.");
    } finally {
        submitBtn.disabled = false;
        submitBtn.textContent = originalLabel;
    }
}

function wireForm(formId, table) {
    const form = document.getElementById(formId);
    const statusEl = document.getElementById("status");
    const submitBtn = form.querySelector("button[type=submit]");

    form.addEventListener("submit", (e) => {
        e.preventDefault();
        submitForm(form, table, statusEl, submitBtn);
    });
}

window.wireForm = wireForm;
