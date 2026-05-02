let currentSort = 'priority';
let taskToDelete = null;

document.addEventListener('DOMContentLoaded', () => {
    loadTasks();
    document.getElementById('taskForm').addEventListener('submit', handleFormSubmit);
    document.querySelectorAll('.sort-btn').forEach(btn => {
        btn.addEventListener('click', () => handleSort(btn.dataset.sort));
    });
    updateActiveSortBtn();
    
    document.getElementById('cancelDeleteBtn').addEventListener('click', closeModal);
    document.getElementById('confirmDeleteBtn').addEventListener('click', confirmDelete);
    document.getElementById('deleteModal').addEventListener('click', (e) => {
        if (e.target.id === 'deleteModal') {
            closeModal();
        }
    });
});

function openModal(taskId) {
    taskToDelete = taskId;
    document.getElementById('deleteModal').classList.add('active');
}

function closeModal() {
    taskToDelete = null;
    document.getElementById('deleteModal').classList.remove('active');
}

async function confirmDelete() {
    if (taskToDelete) {
        try {
            await fetch(`/api/tasks/${taskToDelete}`, { method: 'DELETE' });
            loadTasks();
        } catch (error) {
            console.error('Error deleting task:', error);
        }
    }
    closeModal();
}

async function loadTasks() {
    try {
        const response = await fetch(`/api/tasks?sort_by=${currentSort}`);
        const tasks = await response.json();
        renderTasks(tasks);
    } catch (error) {
        console.error('Error loading tasks:', error);
    }
}

function formatDate(dateString) {
    if (!dateString) return null;
    const date = new Date(dateString);
    return date.toLocaleDateString('pt-BR', { day: '2-digit', month: '2-digit', year: 'numeric' });
}

function renderTasks(tasks) {
    const taskList = document.getElementById('taskList');
    taskList.innerHTML = '';
    
    if (tasks.length === 0) {
        taskList.innerHTML = `
            <div class="empty-state">
                <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">
                    <path d="M19 3H5c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h14c1.1 0 2-.9 2-2V5c0-1.1-.9-2-2-2zm-5 14H7v-2h7v2zm3-4H7v-2h10v2zm0-4H7V7h10v2z"/>
                </svg>
                <p>Nenhuma tarefa encontrada</p>
                <p class="small">Crie sua primeira tarefa acima!</p>
            </div>
        `;
        return;
    }
    
    tasks.forEach(task => {
        const taskItem = document.createElement('div');
        taskItem.className = `task-item priority-${task.priority} ${task.completed ? 'task-completed' : ''}`;
        
        const startDate = formatDate(task.start_date);
        const endDate = formatDate(task.end_date);
        
        taskItem.innerHTML = `
            <div class="d-flex justify-content-between align-items-start">
                <div class="flex-grow-1">
                    <h5 class="task-title">${task.title}</h5>
                    ${task.description ? `<p class="task-description">${task.description}</p>` : ''}
                    <div class="task-badges mb-2">
                        <span class="task-badge badge-category">${task.category}</span>
                        <span class="task-badge badge-priority-${task.priority}">${getPriorityText(task.priority)}</span>
                    </div>
                    ${startDate || endDate ? `
                        <div class="task-dates">
                            ${startDate ? `<span class="task-date"><i class="bi bi-calendar-event"></i> Início: ${startDate}</span>` : ''}
                            ${endDate ? `<span class="task-date"><i class="bi bi-calendar-check"></i> Fim: ${endDate}</span>` : ''}
                        </div>
                    ` : ''}
                </div>
                <div class="task-actions ms-3">
                    <button class="action-btn btn-toggle toggle-btn" data-id="${task.id}">
                        ${task.completed ? 'Desfazer' : 'Concluir'}
                    </button>
                    <button class="action-btn btn-delete delete-btn" data-id="${task.id}">
                        Excluir
                    </button>
                </div>
            </div>
        `;
        
        taskItem.querySelector('.toggle-btn').addEventListener('click', () => toggleTask(task.id));
        taskItem.querySelector('.delete-btn').addEventListener('click', () => deleteTask(task.id));
        
        taskList.appendChild(taskItem);
    });
}

function getPriorityText(priority) {
    const texts = { high: 'Alta', medium: 'Média', low: 'Baixa' };
    return texts[priority] || 'Média';
}

async function handleFormSubmit(e) {
    e.preventDefault();
    
    const startDate = document.getElementById('startDate').value;
    const endDate = document.getElementById('endDate').value;
    
    const data = {
        title: document.getElementById('title').value,
        description: document.getElementById('description').value,
        priority: document.getElementById('priority').value,
        category: document.getElementById('category').value || 'Geral',
        start_date: startDate ? startDate : null,
        end_date: endDate ? endDate : null
    };
    
    try {
        const response = await fetch('/api/tasks', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        
        if (response.ok) {
            document.getElementById('taskForm').reset();
            loadTasks();
        }
    } catch (error) {
        console.error('Error creating task:', error);
    }
}

async function toggleTask(taskId) {
    try {
        await fetch(`/api/tasks/${taskId}/toggle`, { method: 'PUT' });
        loadTasks();
    } catch (error) {
        console.error('Error toggling task:', error);
    }
}

async function deleteTask(taskId) {
    openModal(taskId);
}

function handleSort(sortBy) {
    currentSort = sortBy;
    updateActiveSortBtn();
    loadTasks();
}

function updateActiveSortBtn() {
    document.querySelectorAll('.sort-btn').forEach(btn => {
        btn.classList.toggle('active', btn.dataset.sort === currentSort);
    });
}
