
const API_URL = "/api/tasks";

const $ = id => document.getElementById(id);

let allTasks = [];
let editing = null;
let refreshVersion = 0;


// Common API request function

async function api(path = "", options = {}) {

    const response = await fetch(API_URL + path, {
        ...options,
        headers: {
            "Content-Type": "application/json"
        }
    });

    if (response.status === 204) {
        return null;
    }

    const data = await response.json();

    if (!response.ok) {
        throw new Error(data.error || "Request failed");
    }

    return data;
}


function showMessage(message) {
    $("message").textContent = message;
}


// READ - Get all tasks

async function loadTasks() {

    const version = ++refreshVersion;
    const tasks = await api();

    if (version === refreshVersion) {
        allTasks = tasks;
        renderTasks();
    }
}


// CREATE and UPDATE

$("task-form").addEventListener("submit", async event => {

    event.preventDefault();

    $("submit").disabled = true;

    const task = {
        title: $("title").value,
        description: $("description").value,
        priority: $("priority").value,
        due_date: $("due-date").value || null
    };

    try {

        if (editing === null) {

            await api("", {
                method: "POST",
                body: JSON.stringify(task)
            });

            showMessage("Task created successfully");

        } else {

            await api("/" + editing, {
                method: "PATCH",
                body: JSON.stringify(task)
            });

            showMessage("Task updated successfully");
        }

        resetForm();

        await loadTasks();

    } catch (error) {
        showMessage(error.message);

    } finally {
        $("submit").disabled = false;
    }
});


// UPDATE - Change task status

async function toggleTask(task) {

    await api("/" + task.id, {
        method: "PATCH",
        body: JSON.stringify({
            completed: !task.completed
        })
    });

    await loadTasks();
}


// UPDATE - Populate edit form

function editTask(task) {

    editing = task.id;

    $("title").value = task.title;
    $("description").value = task.description;
    $("priority").value = task.priority;
    $("due-date").value = task.due_date || "";

    $("form-heading").textContent = "Edit Task";
    $("submit").textContent = "Save Changes";
    $("cancel").hidden = false;

    $("title").focus();
}


// DELETE - Delete task

async function deleteTask(id) {

    if (!confirm("Delete this task?")) {
        return;
    }

    await api("/" + id, {
        method: "DELETE"
    });

    if (editing === id) {
        resetForm();
    }

    showMessage("Task deleted successfully");

    await loadTasks();
}


// Reset form

function resetForm() {

    editing = null;

    $("task-form").reset();
    $("description").value = "";

    $("form-heading").textContent = "Add a task";
    $("submit").textContent = "Add Task";
    $("cancel").hidden = true;
}


// Create action buttons

function createButton(label, handler, className = "") {

    const button = document.createElement("button");

    button.type = "button";
    button.textContent = label;
    button.className = className;

    button.addEventListener("click", async () => {

        button.disabled = true;

        try {
            await handler();

        } catch (error) {
            showMessage(error.message);

        } finally {
            button.disabled = false;
        }
    });

    return button;
}


// Display task dashboard

function renderTasks() {

    const container = $("tasks");

    container.replaceChildren();

    const completedCount = allTasks.filter(
        task => task.completed
    ).length;

    $("total").textContent = allTasks.length;

    $("completed").textContent = completedCount;

    $("pending").textContent =
        allTasks.length - completedCount;


    // Search and filter

    const search = $("search").value.trim().toLowerCase();
    const status = $("status").value;
    const priority = $("filter-priority").value;

    const filteredTasks = allTasks.filter(task => {

        const matchesSearch =
            (task.title + " " + task.description)
                .toLowerCase()
                .includes(search);

        const matchesStatus =
            status === "all" ||
            task.completed === (status === "completed");

        const matchesPriority =
            priority === "all" ||
            task.priority === priority;

        return matchesSearch &&
               matchesStatus &&
               matchesPriority;
    });


    // Display each task

    for (const task of filteredTasks) {

        const row = document.createElement("article");

        row.className = task.completed
            ? "task done"
            : "task";

        const content = document.createElement("div");

        const title = document.createElement("h3");
        title.textContent = task.title;

        const description = document.createElement("p");
        description.textContent = task.description;

        const meta = document.createElement("div");
        meta.className = "meta";

        meta.textContent =
            `${task.priority.toUpperCase()} | ` +
            `${task.completed ? "Completed" : "Pending"} | ` +
            `Due: ${task.due_date || "Not set"}`;

        content.append(title, description, meta);

        const actions = document.createElement("div");

        actions.className = "actions";

        actions.append(

            createButton(
                task.completed ? "Reopen" : "Complete",
                () => toggleTask(task)
            ),

            createButton(
                "Edit",
                () => editTask(task),
                "secondary"
            ),

            createButton(
                "Delete",
                () => deleteTask(task.id),
                "danger"
            )
        );

        row.append(content, actions);

        container.append(row);
    }

    if (filteredTasks.length === 0) {

        const empty = document.createElement("p");

        empty.textContent = "No tasks found";

        container.append(empty);
    }
}


// Event listeners

$("cancel").addEventListener("click", resetForm);

$("search").addEventListener("input", renderTasks);

$("status").addEventListener("change", renderTasks);

$("filter-priority").addEventListener("change", renderTasks);


// Initial application load

loadTasks().catch(error => {
    showMessage(error.message);
});
