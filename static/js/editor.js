const form = document.querySelector('#work-form');
const blocks = document.querySelector('#blocks');
const status = document.querySelector('#save-status');
const save = document.querySelector('#save-work');
let dirty = false;

function updateBlock(block) {
  const kind = block.querySelector('[data-field="kind"]').value;
  for (const row of block.querySelectorAll('[data-for]')) {
    row.hidden = row.dataset.for === 'media' ? kind === 'text' : row.dataset.for !== kind;
  }
  const asset = block.querySelector('[data-field="asset_id"]');
  for (const option of asset.options) {
    option.disabled = Boolean(option.value) && option.dataset.media !== kind;
  }
  if (asset.selectedOptions[0]?.disabled) asset.value = '';
}

blocks.querySelectorAll('[data-block]').forEach(updateBlock);
form.addEventListener('input', () => { dirty = true; });
form.addEventListener('change', (event) => {
  dirty = true;
  if (event.target.dataset.field === 'kind') updateBlock(event.target.closest('[data-block]'));
});

document.querySelector('#add-block').addEventListener('click', () => {
  if (blocks.children.length >= 200) {
    status.textContent = '콘텐츠는 최대 200개까지 추가할 수 있습니다.';
    return;
  }
  const block = document.querySelector('#block-template').content.firstElementChild.cloneNode(true);
  blocks.append(block);
  updateBlock(block);
  block.querySelector('select').focus();
  dirty = true;
});

blocks.addEventListener('click', (event) => {
  const button = event.target.closest('button[data-action]');
  if (!button) return;
  const block = button.closest('[data-block]');
  if (button.dataset.action === 'up' && block.previousElementSibling) {
    blocks.insertBefore(block, block.previousElementSibling);
  } else if (button.dataset.action === 'down' && block.nextElementSibling) {
    blocks.insertBefore(block.nextElementSibling, block);
  } else if (button.dataset.action === 'remove') {
    block.remove();
  }
  dirty = true;
});

window.addEventListener('beforeunload', (event) => {
  if (dirty) {
    event.preventDefault();
    event.returnValue = '';
  }
});

form.addEventListener('submit', async (event) => {
  event.preventDefault();
  const data = new FormData(form);
  const payload = {
    title: data.get('title'), slug: data.get('slug'), year: data.get('year'),
    description: data.get('description'), sort_order: Number(data.get('sort_order')),
    blocks: [...blocks.children].map((block) => {
      const field = (name) => block.querySelector(`[data-field="${name}"]`).value;
      const kind = field('kind');
      return {
        ...(block.dataset.id ? {id: Number(block.dataset.id)} : {}),
        kind, text: field('text'), caption: field('caption'), alt_text: field('alt_text'),
        asset_id: kind === 'text' ? null : Number(field('asset_id')) || null,
        print_asset_id: kind === 'video' ? Number(field('print_asset_id')) || null : null,
      };
    }),
  };
  const workId = form.dataset.id;
  if (workId) payload.version = Number(form.dataset.version);
  // Freeze the snapshot being saved; later edits must never be discarded by reload.
  const controls = [...form.elements].map((control) => [control, control.disabled]);
  controls.forEach(([control]) => { control.disabled = true; });
  let navigating = false;
  status.textContent = '저장 중…';
  try {
    const response = await fetch(workId ? `/api/editor/works/${workId}` : '/api/editor/works', {
      method: workId ? 'PUT' : 'POST',
      headers: {'Content-Type': 'application/json', 'X-CSRF-Token': data.get('csrf_token')},
      credentials: 'same-origin',
      body: JSON.stringify(payload),
    });
    const result = await response.json();
    if (!response.ok) throw new Error(result.error || '저장하지 못했습니다.');
    form.dataset.id = result.id;
    form.dataset.version = result.version;
    [...blocks.children].forEach((block, index) => { block.dataset.id = result.blocks[index].id; });
    dirty = false;
    status.textContent = '저장했습니다.';
    // Reload server-rendered fields and the work list after a successful save.
    navigating = true;
    window.location.assign(`/editor?work=${result.id}`);
  } catch (error) {
    status.textContent = error.message || '연결을 확인해주세요. 입력 내용은 이 화면에 남아 있습니다.';
    dirty = true;
  } finally {
    if (!navigating) controls.forEach(([control, disabled]) => { control.disabled = disabled; });
  }
});
