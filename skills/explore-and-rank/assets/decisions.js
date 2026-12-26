function proposal(group, selected) {
  return group.options.find(o => o.id === selected.id);
}

function overrides(group, selection) {
  const { values } = selection;
  const original = proposal(group, selection).values;
  return Object.entries(group.controls)
    .filter(([key]) => values[key] !== original[key])
    .map(([key, field]) => `${key}=${values[key]}${field.unit || ''}`);
}

function current(group) {
  const { active, original } = group;
  return { id: active.id, values: original ? active.values : active.draft };
}

function nameOf(group, selection) {
  return selection.id + ' ' + proposal(group, selection).name;
}

function version(group, selection) {
  return nameOf(group, selection) + (overrides(group, selection).length ? t(' (Customized)', '（自訂）') : '');
}

function matches(group, view) {
  const saved = group.saved;
  return saved?.id === view.id && Object.keys(group.controls).every(key => saved.values[key] === view.values[key]);
}

function decision(group) {
  const prefix = `${group.id} · ${group.name}: `;
  if (group.regenerate) {
    const note = group.feedback.value.trim();
    return prefix + 'Regenerate' + (note ? ' — ' + note : '');
  }
  if (!group.saved) return prefix + 'Undecided';
  const edits = overrides(group, group.saved);
  return prefix + 'Selected ' + nameOf(group, group.saved) + (edits.length ? '; overrides: ' + edits.join(', ') : '');
}

function updateChoice(group) {
  const view = current(group);
  const exact = matches(group, view);
  const select = $('select');
  const prefix = exact ? t('✓ Selected ', '✓ 已選擇 ') : group.saved ? t('Switch to ', '改選 ') : t('Select ', '選擇 ');
  select.textContent = prefix + version(group, view);
  select.setAttribute('aria-pressed', exact);
  $('saved').hidden = exact || (!group.saved && !group.regenerate);
  $('saved').textContent = group.regenerate ? t('Regenerate', '重新提案') : group.saved ? decision(group) : '';
  select.onclick = () => {
    group.saved = exact ? null : { id: view.id, values: { ...view.values } };
    group.regenerate = false;
    refreshDecisions();
  };
}

function addDecision(group) {
  for (const option of group.options) option.draft = { ...option.values };
  group.saved = group.selected || null;
  group.active = group.saved ? proposal(group, group.saved) : group.options[0];
  if (group.saved) group.active.draft = { ...group.saved.values };
  group.original = false;
  group.regenerate = false;
  const row = el('div', '', 'decision');
  group.line = el('span');
  const actions = el('div', '', 'actions');
  group.feedback = el('input');
  group.feedback.type = 'text';
  group.feedback.placeholder = t('Optional feedback', '重提方向（選填）');
  group.feedback.setAttribute('aria-label', group.name + ' · ' + group.feedback.placeholder);
  group.feedback.oninput = () => { group.line.textContent = decision(group); $('status').textContent = ''; };
  group.redo = button('', () => {
    group.regenerate = !group.regenerate;
    group.saved = null;
    refreshDecisions();
    if (group.regenerate) group.feedback.focus();
  });
  group.clear = button(t('Clear', '清除'), () => {
    group.saved = null;
    group.regenerate = false;
    group.feedback.value = '';
    refreshDecisions();
  });
  actions.append(button(t('View ', '查看 ') + group.id, () => {
    show(group);
    group.tab.focus({ preventScroll: true });
    window.scrollTo(0, 0);
  }), group.redo, group.clear);
  row.append(group.line, actions, group.feedback);
  $('lines').append(row);
}

function refreshDecisions() {
  for (const group of spec.groups) {
    group.line.textContent = decision(group);
    group.feedback.hidden = !group.regenerate;
    group.redo.textContent = group.regenerate ? t('Cancel regeneration', '取消重新提案') : t('Regenerate', '重新提案');
    group.clear.disabled = !group.saved && !group.regenerate;
  }
  $('status').textContent = '';
  $('count').textContent = spec.groups.filter(g => g.saved).length + ' / ' + spec.groups.length;
  if (activeGroup) updateChoice(activeGroup);
  else showCombined();
}

async function copyDecisions() {
  const summary = spec.groups.map(decision).join('\n');
  try {
    await navigator.clipboard.writeText(summary);
    $('status').textContent = t('Copied. Paste the decisions into chat.', '已複製，請貼回對話。');
  } catch {
    $('status').textContent = t('Copy manually:', '請手動複製：') + '\n' + summary;
  }
}
