// Live search: hide rows/cards that don't match what the user types
const search = document.getElementById('search');
if (search) {
  search.addEventListener('input', () => {
    const text = search.value.toLowerCase();
    document.querySelectorAll('.searchable').forEach(item => {
      item.style.display = item.textContent.toLowerCase().includes(text) ? '' : 'none';
    });
  });
}

document.querySelectorAll('[data-searchable-select]').forEach(control => {
  const toggle = control.querySelector('.searchable-select__toggle');
  const menu = control.querySelector('.searchable-select__menu');
  const searchInput = control.querySelector('[data-select-search]');
  const valueInput = control.querySelector('[data-select-value]');
  const label = control.querySelector('[data-select-label]');
  const emptyMessage = control.querySelector('.searchable-select__empty');
  const options = Array.from(control.querySelectorAll('.searchable-select__option'));

  const closeMenu = () => {
    menu.hidden = true;
    toggle.setAttribute('aria-expanded', 'false');
  };

  const filterOptions = () => {
    const text = searchInput.value.trim().toLowerCase();
    let visibleCount = 0;
    options.forEach(option => {
      const visible = option.textContent.toLowerCase().includes(text);
      option.hidden = !visible;
      if (visible) visibleCount += 1;
    });
    emptyMessage.hidden = visibleCount > 0;
  };

  toggle.addEventListener('click', () => {
    menu.hidden = !menu.hidden;
    toggle.setAttribute('aria-expanded', String(!menu.hidden));
    if (!menu.hidden) {
      searchInput.value = '';
      filterOptions();
      searchInput.focus();
    }
  });

  searchInput.addEventListener('input', filterOptions);
  searchInput.addEventListener('keydown', event => {
    if (event.key === 'Escape') {
      closeMenu();
      toggle.focus();
    } else if (event.key === 'ArrowDown') {
      const firstVisible = options.find(option => !option.hidden);
      if (firstVisible) {
        event.preventDefault();
        firstVisible.focus();
      }
    }
  });

  options.forEach((option, index) => {
    option.addEventListener('click', () => {
      valueInput.value = option.dataset.value;
      label.textContent = option.textContent.trim();
      options.forEach(item => item.setAttribute('aria-selected', String(item === option)));
      closeMenu();
      toggle.focus();
    });
    option.addEventListener('keydown', event => {
      if (event.key === 'ArrowDown' || event.key === 'ArrowUp') {
        event.preventDefault();
        const direction = event.key === 'ArrowDown' ? 1 : -1;
        const candidates = direction > 0
          ? options.slice(index + 1)
          : options.slice(0, index).reverse();
        const nextOption = candidates.find(item => !item.hidden);
        if (nextOption) nextOption.focus();
        else if (direction < 0) searchInput.focus();
      } else if (event.key === 'Escape') {
        closeMenu();
        toggle.focus();
      }
    });
  });

  document.addEventListener('click', event => {
    if (!control.contains(event.target)) closeMenu();
  });
});

// Ask for confirmation before any form marked with data-confirm is submitted
document.querySelectorAll('form[data-confirm]').forEach(form => {
  form.addEventListener('submit', e => {
    if (!confirm(form.dataset.confirm)) e.preventDefault();
  });
});

// Hide flash messages after 4 seconds
setTimeout(() => document.querySelectorAll('.alert').forEach(a => a.remove()), 4000);


