async function loadData() {
    const response = await fetch('climate-plan.json');
    const data = await response.json();
    return data;
}

const GROUP_ORDER = ['Chap', 'GeoService', 'Chap + GeoService'];

function renderSprintInfo(data) {
    const info = document.getElementById('sprintInfo');
    const s = data.sprint;
    if (!s) {
        info.textContent = '';
        return;
    }
    info.textContent = `${s.name} · ${s.start} – ${s.end}`;
}

function createTabs(onChange) {
    const container = document.createElement('div');
    container.className = 'tabs';

    const objectiveTab = document.createElement('button');
    objectiveTab.className = 'tab active';
    objectiveTab.textContent = 'Show by objective';
    objectiveTab.dataset.view = 'objective';
    container.appendChild(objectiveTab);

    const productTab = document.createElement('button');
    productTab.className = 'tab';
    productTab.textContent = 'Show by product';
    productTab.dataset.view = 'product';
    container.appendChild(productTab);

    container.addEventListener('click', (event) => {
        const tab = event.target.closest('.tab');
        if (!tab) return;
        container.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
        tab.classList.add('active');
        onChange(tab.dataset.view);
    });

    return container;
}

function createIssueItem(item, opts = {}) {
    const li = document.createElement('li');
    li.className = 'issue-item';

    const link = document.createElement('a');
    link.href = `https://dhis2.atlassian.net/browse/${item.key}`;
    link.target = '_blank';
    link.rel = 'noopener noreferrer';
    link.className = 'issue-link';

    if (opts.showGroup && item.group) {
        const prefix = document.createElement('span');
        prefix.className = 'group-prefix';
        prefix.textContent = `${item.group}: `;
        link.appendChild(prefix);
    }

    const title = document.createElement('span');
    title.textContent = item.title;
    link.appendChild(title);

    const icon = document.createElement('span');
    icon.className = 'external-link-icon';
    icon.textContent = '↗';
    link.appendChild(icon);

    li.appendChild(link);

    if (opts.showObjective && item.objectiveName) {
        const suffix = document.createElement('span');
        suffix.className = 'objective-suffix';
        suffix.textContent = `· Objective ${item.objectiveNumber}: ${item.objectiveName}`;
        li.appendChild(suffix);
    }

    return li;
}

function createSection(title, items, itemOpts) {
    const section = document.createElement('section');
    section.className = 'section';

    const heading = document.createElement('h2');
    heading.className = 'section-title';
    heading.innerHTML = title;
    section.appendChild(heading);

    const list = document.createElement('ul');
    list.className = 'issue-list';
    items.forEach(item => list.appendChild(createIssueItem(item, itemOpts)));
    section.appendChild(list);

    return section;
}

function renderByObjective(data, container) {
    container.innerHTML = '';
    if (!data.objectives?.length) {
        container.textContent = 'No items in this sprint.';
        return;
    }
    data.objectives.forEach(objective => {
        const title = `<span class="section-number">Objective ${objective.number} ·</span>${objective.name}`;
        container.appendChild(createSection(title, objective.items, { showGroup: true }));
    });
}

function renderByProduct(data, container) {
    container.innerHTML = '';
    const groups = {};
    (data.objectives || []).forEach(objective => {
        objective.items.forEach(item => {
            const group = item.group || 'Other';
            if (!groups[group]) groups[group] = [];
            groups[group].push({
                ...item,
                objectiveNumber: objective.number,
                objectiveName: objective.name,
            });
        });
    });

    const groupNames = Object.keys(groups).sort((a, b) => {
        const ai = GROUP_ORDER.indexOf(a);
        const bi = GROUP_ORDER.indexOf(b);
        if (ai !== -1 && bi !== -1) return ai - bi;
        if (ai !== -1) return -1;
        if (bi !== -1) return 1;
        return a.localeCompare(b);
    });

    if (!groupNames.length) {
        container.textContent = 'No items in this sprint.';
        return;
    }

    groupNames.forEach(name => {
        container.appendChild(createSection(name, groups[name], { showObjective: true }));
    });
}

async function initialize() {
    const data = await loadData();
    const objectivesContainer = document.getElementById('objectives');

    renderSprintInfo(data);

    const render = (view) => {
        if (view === 'product') {
            renderByProduct(data, objectivesContainer);
        } else {
            renderByObjective(data, objectivesContainer);
        }
    };

    const tabs = createTabs(render);
    objectivesContainer.parentNode.insertBefore(tabs, objectivesContainer);

    render('objective');
}

try {
    await initialize();
} catch (error) {
    console.error('Failed to initialize climate plan:', error);
}
