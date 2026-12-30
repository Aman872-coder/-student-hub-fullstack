const form = document.getElementById("student-form");
const list = document.getElementById("student-list");
const notice = document.getElementById("notice");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const data = Object.fromEntries(new FormData(form).entries());
  const response = await fetch("/api/students", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify(data)
  });
  const result = await response.json();
  if (!response.ok) { notice.textContent = result.error || "Could not save record."; return; }
  notice.textContent = "Student added successfully.";
  form.reset();
  loadStudents();
});

async function loadStudents() {
  const response = await fetch("/api/students");
  if (response.status === 401) { window.location.href = "/login"; return; }
  const students = await response.json();
  list.innerHTML = "";
  if (!students.length) {
    list.innerHTML = '<tr><td colspan="5" class="empty">No records yet. Add your first student above.</td></tr>';
    return;
  }
  students.forEach(s => {
    const row = document.createElement("tr");
    [s.name, s.roll_no, s.course, s.email].forEach(value => {
      const cell = document.createElement("td");
      cell.textContent = value;
      row.appendChild(cell);
    });
    const action = document.createElement("td");
    const button = document.createElement("button");
    button.className = "delete";
    button.textContent = "Delete";
    button.onclick = () => deleteStudent(s.id);
    action.appendChild(button); row.appendChild(action); list.appendChild(row);
  });
}
async function deleteStudent(id) {
  if (!confirm("Delete this student record?")) return;
  const response = await fetch(`/api/students/${id}`, {method: "DELETE"});
  if (response.ok) loadStudents();
  else notice.textContent = "Could not delete record.";
}
