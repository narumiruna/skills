function contrast(a, b) {
  function luminance(hex) {
    return hex.slice(1).match(/../g).reduce((sum, pair, i) => {
      const x = parseInt(pair, 16) / 255;
      const linear = x <= 0.04045 ? x / 12.92 : ((x + 0.055) / 1.055) ** 2.4;
      return sum + linear * [0.2126, 0.7152, 0.0722][i];
    }, 0.05);
  }
  const ratio = luminance(a) / luminance(b);
  return Math.max(ratio, 1 / ratio);
}

function createControls(root, group, change) {
  const fields = Object.entries(group.controls);
  const colors = fields.filter(([, f]) => f.type === 'color').map(([key]) => key);
  const sync = [];
  root.replaceChildren();

  if (colors.length) {
    const presets = el('div', '', 'palettes');
    root.append(el('small', t('Apply a palette to the draft', '套用色盤到草稿'), 'minimalist-muted'), presets);
    for (const [name, palette] of Object.entries(group.palettes)) {
      const apply = button(name, () => {
        change(Object.fromEntries(colors.map((key, i) => [key, palette[i].toUpperCase()])));
      });
      const strip = el('span', '', 'swatches');
      for (const value of palette) {
        const swatch = el('span');
        swatch.style.backgroundColor = value;
        strip.append(swatch);
      }
      apply.prepend(strip);
      presets.append(apply);
    }
  }

  const inputs = el('div', '', 'fields');
  root.append(inputs);
  for (const [key, field] of fields) {
    const color = field.type === 'color';
    const row = el('div', '', field.type);
    const picker = el('input');
    const entry = el('input');
    const metric = el('small', '', 'minimalist-muted');
    const label = el('label', field.label);
    picker.type = field.type;
    picker.id = label.htmlFor = 'field-' + key;
    entry.type = color ? 'text' : 'number';
    entry.setAttribute('aria-label', field.label + (color ? ' HEX' : ' ' + (field.unit || t('value', '數值'))));
    if (color) {
      entry.pattern = '#[0-9a-fA-F]{6}';
      entry.maxLength = 7;
      entry.spellcheck = false;
      row.append(label, metric, picker, entry);
    } else {
      for (const input of [entry, picker]) {
        input.min = field.min;
        input.max = field.max;
        input.step = field.step;
      }
      row.append(label, entry, el('span', field.unit || ''), picker);
    }
    inputs.append(row);
    picker.oninput = entry.oninput = ({ target }) => {
      if (!target.validity.valid || !target.value) return;
      change({ [key]: color ? target.value.toUpperCase() : target.valueAsNumber });
    };
    entry.onblur = () => { entry.value = picker.value.toUpperCase(); };
    entry.onkeydown = event => { if (event.key === 'Enter') entry.blur(); };
    sync.push(values => {
      const value = String(values[key]);
      if (picker.value.toUpperCase() !== value) picker.value = value;
      if (document.activeElement !== entry) entry.value = value;
      if (color && field.against) {
        const bg = field.against.startsWith('#') ? field.against : values[field.against];
        const ratio = contrast(value, bg);
        metric.textContent = ratio.toFixed(2) + ':1' + (ratio < 4.5 ? ' (< 4.5)' : '');
      }
    });
  }
  return (values, readOnly) => {
    for (const update of sync) update(values);
    for (const field of root.querySelectorAll('button,input')) field.disabled = readOnly;
  };
}
